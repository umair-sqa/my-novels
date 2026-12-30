#!/usr/bin/env python3
"""Decides whether chapters of New Wolf World may be called verified, or locked.

    python3 12-STUDIO/tools/release_gate.py 1-30            report only
    python3 12-STUDIO/tools/release_gate.py 1-30 --lock     copy to 07-CHAPTERS/, only if every chapter in the batch passes
    python3 12-STUDIO/tools/release_gate.py --selftest      prove that the gate refuses what it should refuse

check_book.py answers "does the file obey the mechanical rules?". This answers a different question: "has somebody other
than the writer read these exact words and passed them?". The first can never stand in for the second.

A chapter is VERIFIED when all of this holds:
  1. check_book.py finds nothing wrong with it.
  2. signoffs.json has a "pass" for the exact SHA-256 of the current file. One changed letter and the sign-off is void.
  3. The person who signed didn't write or fix that version.
  4. The sign-off lists no open blocker or major for the chapter.
A batch may be LOCKED when every chapter in it is verified and no blocker or major is open against its arc.
Nothing here publishes anything. Umair does that.
"""
import hashlib, json, shutil, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from check_book import ARCS, LOCKED, current, problems  # noqa: E402

SIGNOFFS = HERE.parent / "signoffs.json"
STOPS = {"blocker", "major"}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def reasons(data, chapter, signoffs):
    """Everything that stops this exact file from being verified. An empty list means verified."""
    out = [f"mechanical: {p}" for p in problems(data.decode("utf-8"))]
    digest = sha(data)
    mine = [s for s in signoffs if s["chapter"] == chapter]
    exact = [s for s in mine if s["sha256"] == digest]
    if not mine:
        return out + ["editorial: nobody has signed it off"]
    if not exact:
        return out + ["editorial: the text changed after the last sign-off"]
    last = exact[-1]
    if last["reader"] == last["writer"]:
        out.append("editorial: signed off by the person who wrote it")
    if last["read"] != "full":
        out.append("editorial: the reader didn't read the whole chapter")
    if last["verdict"] != "pass":
        out.append("editorial: the reader put it on hold")
    out += [f"open {o['severity']}: {o['what']}" for o in last["open"] if o["severity"] in STOPS]
    return out


def states(book=None):
    """Chapter number to 'Verified' or 'Candidate', for the register."""
    log = json.loads(SIGNOFFS.read_text(encoding="utf-8")) if SIGNOFFS.exists() else {"chapters": []}
    return {n: "Candidate" if reasons(f.read_bytes(), n, log["chapters"]) else "Verified" for n, (_, f) in (book or current()).items()}


def selftest():
    good = ("# Chapter 1: Test\n\n" + "\n\n".join(["word " * 50] * 41)).encode()
    s = {"chapter": 1, "sha256": sha(good), "reader": "B", "writer": "A", "read": "full", "verdict": "pass", "open": []}
    major = [{"severity": "major", "what": "x"}]
    cases = [
        ("a clean chapter passes", good, [s], False),
        ("no sign-off", good, [], True),
        ("one letter changed after the sign-off", good.replace(b"word", b"ward", 1), [s], True),
        ("signed by its own writer", good, [{**s, "reader": "A"}], True),
        ("only skimmed", good, [{**s, "read": "part"}], True),
        ("on hold", good, [{**s, "verdict": "hold"}], True),
        ("an open major", good, [{**s, "open": major}], True),
        ("an open minor passes", good, [{**s, "open": [{"severity": "minor", "what": "x"}]}], False),
        ("a later hold beats an earlier pass", good, [s, {**s, "verdict": "hold"}], True),
        ("too short, though signed", good[:3000], [{**s, "sha256": sha(good[:3000])}], True),
    ]
    failed = [name for name, data, log, refuse in cases if bool(reasons(data, 1, log)) != refuse]
    print(f"{len(cases) - len(failed)} of {len(cases)} self-tests pass", *failed, sep="\n  ")
    return 1 if failed else 0


def main():
    if "--selftest" in sys.argv:
        return selftest()
    a, b = map(int, next(x for x in sys.argv[1:] if x[0].isdigit()).split("-"))
    log, book = json.loads(SIGNOFFS.read_text(encoding="utf-8")), current()
    stopped = 0
    for n in range(a, b + 1):
        why = reasons(book[n][1].read_bytes(), n, log["chapters"]) if n in book else ["there is no such chapter"]
        stopped += bool(why)
        for w in why:
            print(f"Chapter {n}: {w}")
    arcs = {arc for arc, _, x, y in ARCS if x <= b and y >= a}
    held = [f for f in log["arcs"] if f["arc"] in arcs and f["state"] == "open" and f["severity"] in STOPS]
    for f in held:
        print(f"Arc {f['arc']}: open {f['severity']} {f['id']}: {f['what']}")
    total = b - a + 1
    print(f"{total - stopped} of {total} chapters verified, {len(held)} open against the arc")
    if stopped or held:
        print("NOT READY TO LOCK")
        return 1
    print("READY TO LOCK")
    if "--lock" in sys.argv:
        LOCKED.mkdir(exist_ok=True)
        for n in range(a, b + 1):
            target = LOCKED / f"CHAPTER-{n:04d}.md"
            if target.exists() and sha(target.read_bytes()) != sha(book[n][1].read_bytes()):
                print(f"Chapter {n}: a different locked copy exists. Nobody changes that without an entry in DECISIONS.md")
                return 1
        for n in range(a, b + 1):
            shutil.copyfile(book[n][1], LOCKED / f"CHAPTER-{n:04d}.md")
        print(f"locked {total} chapters in {LOCKED.name}/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
