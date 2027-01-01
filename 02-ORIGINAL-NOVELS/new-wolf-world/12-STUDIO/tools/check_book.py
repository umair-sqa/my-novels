#!/usr/bin/env python3
"""Checks the chapter files of New Wolf World. It only reads. It writes nothing, anywhere.

    python3 12-STUDIO/tools/check_book.py             the mechanical check
    python3 12-STUDIO/tools/check_book.py --selftest  prove that it refuses what it should refuse

Files: Chapters 1 to 100 are all there, every name is well formed, no chapter is locked twice, and every protected file still
has the hash in 12-STUDIO/protected.sha256. Text: length, paragraphs, dashes, quotes, animals that don't exist here, and
whether an old mistake has come back. "0 problems" covers a small part of the contract, and says nothing about quality.

    check_style.py     counts habits that the contract warns about, for a person to judge
    check_records.py   checks the story files: IDs, dates, journeys, the 204, the findings register, links
    release_gate.py    says how far each chapter has got, and what stops it
    build_book.py      makes the registers and the reading copies, outside the protected folders
"""
import hashlib, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
DRAFTS, LOCKED, MANIFEST = ROOT / "11-REVISION", ROOT / "07-CHAPTERS", ROOT / "12-STUDIO" / "protected.sha256"
ARCS = [(1, "The Stray", 1, 30), (2, "Fourteen Fires", 31, 65), (3, "Oath Day", 66, 100)]
LAST = ARCS[-1][3]
DRAFT_NAME, LOCKED_NAME = r"CHAPTER-(\d{4})-draft-v([1-9]\d*)\.md", r"CHAPTER-(\d{4})\.md"
OTHER_DRAFT_FILES = r"ARC-\d{2}-(?:read-in-order|report)\.md|CHAPTER-\d{4}-(?:plan|report-v\d+)\.md|\.gitkeep|README\.md"
NO_SUCH_ANIMAL = r"\b(?:dogs?|fox(?:es)?|hounds?|pupp(?:y|ies)|jackals?|coyotes?)\b"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def current(folder=DRAFTS):
    found = {}
    for f in folder.iterdir():
        m = re.fullmatch(DRAFT_NAME, f.name)
        if m and int(m[2]) > found.get(int(m[1]), (0, None))[0]:
            found[int(m[1])] = (int(m[2]), f)
    return dict(sorted(found.items()))


def coverage(drafts, locked, last=LAST):
    """Names of files in, problems out. Nothing is guessed from a name that isn't well formed."""
    out, seen = [], set()
    for name in sorted(drafts):
        m = re.fullmatch(DRAFT_NAME, name)
        if not m and not re.fullmatch(OTHER_DRAFT_FILES, name):
            out.append(f"11-REVISION: '{name}' isn't a chapter name")
        elif m:
            seen.add(int(m[1]))
    out += [f"Chapter {n} is missing" for n in range(1, last + 1) if n not in seen]
    out += [f"Chapter {n} is outside 1 to {last}" for n in sorted(seen) if not 1 <= n <= last]
    copies = {}
    for name in sorted(locked):
        m = re.match(r"\D*0*(\d+)", name)
        if not re.fullmatch(LOCKED_NAME, name) and name not in (".gitkeep", "README.md"):
            out.append(f"07-CHAPTERS: '{name}' isn't a locked chapter's name")
        if m and name.lower().startswith("chapter"):
            copies.setdefault(int(m[1]), []).append(name)
    out += [f"Chapter {n} is locked {len(names)} times: {', '.join(names)}" for n, names in copies.items() if len(names) > 1]
    return out


def tree(folders=(DRAFTS, LOCKED), root=ROOT):
    return {f.relative_to(root).as_posix(): sha(f.read_bytes()) for d in folders for f in sorted(d.rglob("*")) if f.is_file()}


def protection(now, manifest):
    """A protected file may not change or vanish. A new one is reported, so that nobody slips one in."""
    was = {line.split("  ", 1)[1]: line.split("  ", 1)[0] for line in manifest.splitlines() if line and not line.startswith("#")}
    if not was:
        return ["protected.sha256 is empty, so nothing is protected"]
    out = [f"protected: {p} is gone" for p in was if p not in now]
    out += [f"protected: {p} has changed" for p in was if p in now and now[p] != was[p]]
    return out + [f"protected: {p} is new, and isn't in protected.sha256" for p in now if p not in was]


def problems(text):
    out, words, paras = [], len(text.split()), text.split("\n\n")
    if not 2000 <= words <= 2500:
        out.append(f"{words} words")
    if re.search("[\u2013\u2014]", text):
        out.append("a dash")
    longest = max(len(p.split()) for p in paras)
    if longest > 69:
        out.append(f"a paragraph of {longest} words")
    for i, p in enumerate(paras):
        runs_on = i + 1 < len(paras) and paras[i + 1].lstrip("*").startswith('"')
        if p.count('"') % 2 and not runs_on:
            out.append(f"open quote: {p[:40]}")
    animals = re.findall(NO_SUCH_ANIMAL, text, re.I)
    if animals:
        out.append(f"animals that don't exist here: {animals}")
    return out


def everything():
    out = coverage([f.name for f in DRAFTS.iterdir()], [f.name for f in LOCKED.iterdir()] if LOCKED.exists() else [])
    out += protection(tree(), MANIFEST.read_text(encoding="utf-8")) if MANIFEST.exists() else ["protected.sha256 is missing"]
    book = {n: f.read_text(encoding="utf-8") for n, (_, f) in current().items()}
    out += [f"Chapter {n}: {p}" for n, text in book.items() for p in problems(text)]
    flat = {n: " ".join(t.split()) for n, t in book.items()}
    for p in json.loads((HERE / "proofs.json").read_text(encoding="utf-8")):
        text = flat.get(p["chapter"], "")
        out += [f"{p['id']}: still in Chapter {p['chapter']}: {s}" for s in p.get("gone", []) if s in text]
        out += [f"{p['id']}: missing from Chapter {p['chapter']}: {s}" for s in p.get("there", []) if s not in text]
    return out, len(book), sum(len(t.split()) for t in book.values())


def selftest():
    names = [f"CHAPTER-{n:04d}-draft-v1.md" for n in range(1, 101)]
    manifest = "aa  11-REVISION/x.md\n"
    cases = [
        ("all hundred, well named", coverage(names, ["CHAPTER-0001.md"]), False),
        ("a missing chapter", coverage(names[1:], []), True),
        ("a chapter past the end", coverage(names + ["CHAPTER-0101-draft-v1.md"], []), True),
        ("a badly formed draft name", coverage(names + ["CHAPTER-7-draft-v2.md"], []), True),
        ("a stray file among the drafts", coverage(names + ["notes.txt"], []), True),
        ("a badly formed locked name", coverage(names, ["CHAPTER-0001-final.md"]), True),
        ("a chapter locked twice", coverage(names, ["CHAPTER-0001.md", "chapter-1.md"]), True),
        ("a protected file unchanged", protection({"11-REVISION/x.md": "aa"}, manifest), False),
        ("a protected file changed", protection({"11-REVISION/x.md": "ab"}, manifest), True),
        ("a protected file gone", protection({}, manifest), True),
        ("a file slipped into a protected folder", protection({"11-REVISION/x.md": "aa", "11-REVISION/y.md": "cc"}, manifest), True),
        ("an empty manifest", protection({}, ""), True),
        ("too short", problems("word " * 1999), True),
        ("a dash", problems("\n\n".join(["word " * 50] * 41) + "\u2014"), True),
    ]
    failed = [name for name, found, refuse in cases if bool(found) != refuse]
    print(f"check_book: {len(cases) - len(failed)} of {len(cases)} self-tests pass", *failed, sep="\n  ")
    return 1 if failed else 0


def main():
    if "--selftest" in sys.argv:
        return selftest()
    out, chapters, words = everything()
    print(*out, f"{chapters} chapters, {words:,} words, {len(out)} mechanical problems", sep="\n")
    return 1 if out else 0


if __name__ == "__main__":
    sys.exit(main())
