#!/usr/bin/env python3
"""Checks every current chapter of New Wolf World and rebuilds the register and the read-in-order files.

Run from anywhere:  python3 12-STUDIO/tools/check_book.py [--write]
Without --write it only reports. It never edits a chapter.

This is the mechanical check: length, paragraphs, dashes, quotes, and whether old mistakes have come back. It says nothing about
whether a chapter is any good. That is release_gate.py, and it needs a reader.
"""
import hashlib, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DRAFTS, LOCKED, HERE = ROOT / "11-REVISION", ROOT / "07-CHAPTERS", Path(__file__).resolve().parent
ARCS = [(1, "The Stray", 1, 30), (2, "Fourteen Fires", 31, 65), (3, "Oath Day", 66, 100)]
NO_SUCH_ANIMAL = r"\b(?:dogs?|fox(?:es)?|hounds?|pupp(?:y|ies)|jackals?|coyotes?)\b"


def current():
    found = {}
    for f in DRAFTS.glob("CHAPTER-*-draft-v*.md"):
        n, v = map(int, re.match(r"CHAPTER-(\d+)-draft-v(\d+)", f.name).groups())
        if v > found.get(n, (0, None))[0]:
            found[n] = (v, f)
    return dict(sorted(found.items()))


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


def main():
    write, bad, rows, total = "--write" in sys.argv, 0, [], 0
    book = {n: (v, f, f.read_text(encoding="utf-8")) for n, (v, f) in current().items()}
    from release_gate import states  # who signed what. The mechanical check itself never verifies a chapter

    verified = states()
    for n, (v, f, text) in book.items():
        issues = problems(text)
        bad += bool(issues)
        total += len(text.split())
        digest = hashlib.sha256(f.read_bytes()).hexdigest()
        lock = list(LOCKED.glob(f"CHAPTER-{n:04d}*.md")) if LOCKED.exists() else []
        state = verified.get(n, "Candidate")
        if lock:
            same = hashlib.sha256(lock[0].read_bytes()).hexdigest() == digest
            state = "Locked" if same else "LOCKED COPY DIFFERS"
            bad += not same
        rows.append(f"| {n} | {text.splitlines()[0].split(': ', 1)[-1]} | v{v} | {state} | {len(text.split())} | `{digest[:12]}` |")
        for i in issues:
            print(f"Chapter {n} v{v}: {i}")

    flat = {n: " ".join(t.split()) for n, (_, _, t) in book.items()}
    for p in json.loads((HERE / "proofs.json").read_text(encoding="utf-8")):
        text = flat[p["chapter"]]
        for s in p.get("gone", []):
            if s in text:
                bad += 1
                print(f"{p['id']}: still in Chapter {p['chapter']}: {s}")
        for s in p.get("there", []):
            if s not in text:
                bad += 1
                print(f"{p['id']}: missing from Chapter {p['chapter']}: {s}")

    if write:
        head = (
            "# Manuscript Register\n\nMade by `tools/check_book.py --write`. Don't edit it by hand. The states are explained in "
            "[README.md](README.md), section 5.\n\nThe version here is the current one. Older versions stay in the folder and are never edited. "
            "**Candidate** means that a file exists and passes the mechanical rules. **Verified** means that somebody who didn't write it has read "
            "these exact words and passed them ([signoffs.json](signoffs.json)). **Locked** means that a copy is in `07-CHAPTERS/`. "
            "**Published** is Umair's to say.\n\n"
            f"{len(book)} chapters, {total:,} words.\n\n| Ch | Title | Version | State | Words | SHA-256 starts |\n|---|---|---|---|---|---|\n"
        )
        (HERE.parent / "12-MANUSCRIPT-REGISTER.md").write_text(head + "\n".join(rows) + "\n", encoding="utf-8")
        for arc, name, a, b in ARCS:
            parts = [
                f"# New Wolf World: The Packless Wolf\n\nArc {arc}, {name}. Chapters {a} to {b}, joined for reading from the current version "
                "of each chapter. The chapter files in this folder are the originals.\n"
            ]
            parts += [re.sub(r"^# ", "## ", book[n][2].strip(), count=1) for n in range(a, b + 1)]
            (DRAFTS / f"ARC-{arc:02d}-read-in-order.md").write_text("\n\n".join(parts) + "\n", encoding="utf-8")
    print(f"{len(book)} chapters, {total:,} words, {bad} problems")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
