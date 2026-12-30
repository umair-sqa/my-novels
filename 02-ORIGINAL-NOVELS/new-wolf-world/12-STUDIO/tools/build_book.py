#!/usr/bin/env python3
"""Makes the registers and one reading copy for each arc.

    python3 12-STUDIO/tools/build_book.py                 writes READING-COPY/ and the two registers in 12-STUDIO/
    python3 12-STUDIO/tools/build_book.py --out /tmp/x    writes everything there instead
    python3 12-STUDIO/tools/build_book.py --selftest

It never writes in 11-REVISION/ or 07-CHAPTERS/, and it compares every file in them before and after. It builds nothing if a
chapter is missing or a protected file has changed.
"""
import json, re, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from check_book import ARCS, DRAFTS, LOCKED, ROOT, current, everything, sha, tree  # noqa: E402
from release_gate import states  # noqa: E402

STUDIO, PROTECTED = HERE.parent, (DRAFTS.resolve(), LOCKED.resolve())


def allowed(folder):
    folder = Path(folder).resolve()
    return not any(folder == p or p in folder.parents or folder in p.parents and folder != ROOT for p in PROTECTED)


def findings_table():
    """11-FINDINGS-REGISTER.md, from findings.json. check_records.py makes it again and compares."""
    def where(s):
        c = s.get("chapters", [])
        return {"book": "The book", "tools": "The scripts", "publication": "Publishing", "arc": f"Arc {s.get('arc')}", "plan": f"The plan, before Arc {s.get('before_arc')}",
                "chapter": f"{c[0]} to {c[-1]}" if len(c) > 6 else ", ".join(map(str, c))}.get(s["level"], "?")
    out = ["# Findings Register", "", "Made by `tools/build_book.py` from [findings.json](findings.json). Don't edit it by hand. The story behind each one is in [11-FINDINGS.md](11-FINDINGS.md).", ""]
    findings = json.loads((STUDIO / "findings.json").read_text(encoding="utf-8"))["findings"]
    order = {"blocker": 0, "major": 1, "minor": 2, "opportunity": 3}
    settled = ("verified", "closed", "rejected")
    for title, rows in (("Not settled", [f for f in findings if f["lifecycle"] not in settled]), ("Settled", [f for f in findings if f["lifecycle"] in settled])):
        out += [f"## {title}: {len(rows)}", "", "| ID | Severity | State | Where | What | Fix | Evidence | Ruled on by |", "|---|---|---|---|---|---|---|---|"]
        for f in sorted(rows, key=lambda f: order[f["severity"]]):
            cells = [f["id"], f["severity"], f["lifecycle"], where(f["scope"]), f["what"], f["fix"], f["evidence"], ", ".join(f["verifier"]) or "Nobody but the writer"]
            out.append("| " + " | ".join(c.replace("|", "/").replace("\n", " ") for c in cells) + " |")
        out.append("")
    return "\n".join(out)


def chapter_table():
    state, rows, total = states(), [], 0
    for n, (v, f) in current().items():
        text = f.read_text(encoding="utf-8")
        total += len(text.split())
        rows.append(f"| {n} | {text.splitlines()[0].split(': ', 1)[-1]} | v{v} | {state[n][0]} | {state[n][1]} | {len(text.split())} | `{sha(f.read_bytes())[:12]}` |")
    return ("# Manuscript Register\n\nMade by `tools/build_book.py`. Don't edit it by hand. The version is the current one, the highest in `11-REVISION/`. The states are explained in "
            "[README.md](README.md), section 5.\n\n**AI pass:** an AI that didn't write it passed these exact words, and nothing serious is unsettled that touches the chapter. **Held:** something is. "
            "`tools/release_gate.py` says what. **Locked copy:** whether `07-CHAPTERS/` has this text. A locked copy can be on hold too. Nobody outside the writing sessions has accepted any "
            f"chapter, and Umair hasn't approved any for publishing.\n\n{len(rows)} chapters, {total:,} words.\n\n| Ch | Title | Version | State | Locked copy | Words | SHA-256 starts |\n|---|---|---|---|---|---|---|\n" + "\n".join(rows) + "\n")


def build(reading, registers):
    if not allowed(reading) or not allowed(registers):
        print("refused: that folder holds the drafts or the locked chapters")
        return 1
    wrong = [p for p in everything()[0] if p.startswith("protected") or "missing" in p or "locked" in p]
    if wrong:
        print(*wrong, "refused: put that right first", sep="\n")
        return 1
    before = tree()
    for folder in (reading, registers):
        folder.mkdir(parents=True, exist_ok=True)
    (registers / "12-MANUSCRIPT-REGISTER.md").write_text(chapter_table(), encoding="utf-8")
    (registers / "11-FINDINGS-REGISTER.md").write_text(findings_table(), encoding="utf-8")
    book = {n: f.read_text(encoding="utf-8") for n, (_, f) in current().items()}
    for arc, name, a, b in ARCS:
        parts = [f"# New Wolf World: The Packless Wolf\n\nArc {arc}, {name}. Chapters {a} to {b}, joined for reading. Made by a script from the current version of each chapter, so don't edit it here.\n"]
        parts += [re.sub(r"^# ", "## ", book[n].strip(), count=1) for n in range(a, b + 1)]
        (reading / f"ARC-{arc:02d}.md").write_text("\n\n".join(parts) + "\n", encoding="utf-8")
    if tree() != before:
        print("STOP: a protected file changed while this ran")
        return 1
    print(f"wrote two registers and {len(ARCS)} reading copies. {len(before)} protected files are the same before and after")
    return 0


def selftest():
    before = tree()
    with tempfile.TemporaryDirectory() as t:
        link = Path(t) / "link"
        link.symlink_to(DRAFTS)
        cases = [("the drafts", build(DRAFTS, Path(t)), 1), ("the locked chapters", build(LOCKED, Path(t)), 1), ("a folder inside the drafts", build(DRAFTS / "x", Path(t)), 1),
                 ("a link to the drafts", build(link, Path(t)), 1), ("registers among the drafts", build(Path(t), DRAFTS), 1), ("a temporary folder", build(Path(t) / "a", Path(t) / "b"), 0),
                 ("nothing protected changed", int(tree() != before), 0)]
    failed = [name for name, got, want in cases if got != want]
    print(f"build_book: {len(cases) - len(failed)} of {len(cases)} self-tests pass", *failed, sep="\n  ")
    return 1 if failed else 0


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(selftest())
    out = Path(sys.argv[sys.argv.index("--out") + 1]) if "--out" in sys.argv else None
    sys.exit(build(out or ROOT / "READING-COPY", out or STUDIO))
