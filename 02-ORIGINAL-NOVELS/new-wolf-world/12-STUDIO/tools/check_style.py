#!/usr/bin/env python3
"""Counts the habits that Umair's contract warns about. It only reads, and it only advises.

    python3 12-STUDIO/tools/check_style.py          totals for each arc, and the chapters that stand out
    python3 12-STUDIO/tools/check_style.py 28       every place in Chapter 28
    python3 12-STUDIO/tools/check_style.py --selftest

A script can find a phrase. It can't tell a slip from a good line, so nothing here passes or fails a chapter. A reader does that.
Speech is left out, because people may say what they like.
"""
import re, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_book import ARCS, current  # noqa: E402

FEEL = (r"(?:afraid|angry|ashamed|delighted|disappointed|embarrassed|excited|frightened|furious|guilty|happy|jealous|lonely|miserable|nervous|"
        r"proud|puzzled|relieved|sad|scared|surprised|terrified|upset|worried|anger|fear|grief|joy|pride|relief|sadness|shame|surprise|terror)")
HABITS = {
    "a feeling named in the narration": rf"\b(?:was|were|felt|looked|seemed|with|in|of|had been|very|so|too|rather|a bit) {FEEL}\b",
    "it wasn't X, it was Y": r"\b(?:It|He|She|They|That|This) (?:wasn't|weren't|didn't)[^.?!\n]{1,60}\. (?:It|He|She|They|That|This) (?:was|were|did)\b",
    "inside somebody else's head": r"\b(?:Teck|Marl|Ketta|Sorrel|Pym|Hild|Coll|Dunn|Berrand|Harrow|Lennart|Brannoc) (?:thought|knew|wondered|remembered|hoped|realised|decided)\b",
    "had got, he'd got": r"\b(?:had got|\w+'d got)\b",
    "as you'd, the way you'd": r"\b(?:as|the way|like when) you'd\b",
    "as long as it takes": r"\bas long as it (?:takes|took)\b",
    "nobody spoke": r"\b(?:Nobody|No one) (?:spoke|said anything|answered|moved)\b",
}


def narration(text):
    return re.sub(r'"[^"\n]*(?:"|$)', lambda m: " " * len(m[0]), text, flags=re.M)


def selftest():
    cases = [("a feeling named in the narration", "He was afraid of it.", 1), ("a feeling named in the narration", "He put it down.", 0), ("it wasn't X, it was Y", "It wasn't cold. It was dark.", 1),
             ("had got, he'd got", "He'd got the lamp.", 1), ("had got, he'd got", "He had the lamp.", 0), ("nobody spoke", 'Nobody spoke.', 1), ("nobody spoke", '"Nobody spoke," he said.', 0)]
    bad = [c for c in cases if bool(re.search(HABITS[c[0]], narration(c[1]))) != bool(c[2])]
    print(f"check_style: {len(cases) - len(bad)} of {len(cases)} self-tests pass", *bad, sep="\n  ")
    return 1 if bad else 0


def main():
    if "--selftest" in sys.argv:
        return selftest()
    book = {n: f.read_text(encoding="utf-8") for n, (_, f) in current().items()}
    if len(sys.argv) > 1:
        text = narration(book[int(sys.argv[1])])
        for name, p in HABITS.items():
            for m in re.finditer(p, text):
                print(f"{name}: ...{' '.join(text[max(0, m.start() - 40):m.end() + 40].split())}...")
        return 0
    print(f"{'for every 10,000 words of narration':42}" + "".join(f"{'Arc ' + str(a[0]):>8}" for a in ARCS))
    words = {a: sum(len(narration(book[n]).split()) for n in range(x, y + 1)) for a, _, x, y in ARCS}
    for name, p in HABITS.items():
        hits = {n: len(re.findall(p, narration(t))) for n, t in book.items()}
        most = sorted(hits, key=hits.get, reverse=True)[:4]
        print(f"{name:42}" + "".join(f"{10000 * sum(hits[n] for n in range(x, y + 1)) / words[a]:8.1f}" for a, _, x, y in ARCS)
              + "   most in " + ", ".join(f"{n} ({hits[n]})" for n in most if hits[n]))
    ends = {n: t.rstrip().rstrip("*").endswith('"') for n, t in book.items()}
    print(f"{'chapters that end on speech':42}" + "".join(f"{sum(ends[n] for n in range(x, y + 1)):8d}" for _, _, x, y in ARCS))
    run = longest = last = 0
    for n in sorted(ends):
        run = run + 1 if ends[n] else 0
        if run > longest:
            longest, last = run, n
    print(f"longest run of endings on speech: {longest}, Chapters {last - longest + 1} to {last}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
