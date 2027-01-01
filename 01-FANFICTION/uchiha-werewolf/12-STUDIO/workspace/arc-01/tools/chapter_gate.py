#!/usr/bin/env python3
"""Mechanical prose gate for Uchiha Werewolf chapters (project-specific D16 mechanical checks; root Naruto pipeline is scoped to another novel).

Usage: python3 chapter_gate.py <draft.md> [--corpus DIR ...]
Corpus defaults: ../../../07-CHAPTERS and sibling drafts in ../drafts (the file itself excluded).
Exit 1 on mechanical FAIL. PASS does not certify editorial or author approval.
Rhetorical patterns/overlap/paragraph length are contextual warnings; legitimate dialogue is allowed.
"""
import re, sys, os, json, hashlib, argparse, glob

ap = argparse.ArgumentParser()
ap.add_argument("file")
ap.add_argument("--corpus", action="append")
ap.add_argument("--min", type=int, default=2000)
ap.add_argument("--target-lo", type=int, default=2200)
ap.add_argument("--target-hi", type=int, default=2500)
a = ap.parse_args()

here = os.path.dirname(os.path.abspath(__file__))
root = os.path.abspath(os.path.join(here, "..", "..", ".."))
corpus_dirs = a.corpus or [os.path.join(root, "07-CHAPTERS"), here + "/.."]

raw = open(a.file, "rb").read()
s = raw.decode("utf-8")
fails, warns = [], []

def ctx(m, n=40):
    return s[max(0, m.start() - n): m.end() + n].replace("\n", " ")

words = len(s.split())
if words < a.min:
    fails.append(f"words {words} < floor {a.min}")
elif words < a.target_lo or words > a.target_hi:
    warns.append(f"words {words} outside target {a.target_lo}-{a.target_hi}")

for ch, name in (("\u2014", "em dash"), ("\u2013", "en dash")):
    for m in re.finditer(ch, s):
        fails.append(f"{name}: {ctx(m)!r}")

# paragraphs
paras = [p for p in re.split(r"\n\s*\n", s) if p.strip() and not p.lstrip().startswith("#") and p.strip() not in ("***", "---")]
maxp = 0
for p in paras:
    n = len(p.split())
    maxp = max(maxp, n)
    if n > 70:
        warns.append(f"paragraph {n} words: {p[:70]!r}")
    if p.count('"') % 2:
        fails.append(f"odd quote marks: {p[:70]!r}")
    if p.count("*") % 2:
        fails.append(f"odd italic stars: {p[:70]!r}")

# sentences: rhetoric patterns are advisory, not proof of bad prose.
prose = "\n".join(paras)
sents = [x.strip() for x in re.split(r"(?<=[.!?\u2026])[\"\u201d\u2019)\*]*\s+", prose) if x.strip()]
def strip_q(x): return re.sub(r'^[\"\u201c*]+', "", x)
for i, x in enumerate(sents):
    t = strip_q(x)
    nxt = strip_q(sents[i + 1]) if i + 1 < len(sents) else ""
    if re.fullmatch(r"not[.!]?", t, re.I):
        warns.append(f"pivot 'Not.': {x!r}")
    prev = strip_q(sents[i - 1]) if i else ""
    if re.match(r"not\b", t, re.I) and (len(prev.split()) <= 8 or re.match(r"(it'?s|it is|that'?s|that is|but)\b", nxt, re.I)):
        warns.append(f"pivot 'X. Not Y' / 'Not X. It's Y': {prev[:40]!r} / {x[:70]!r}")
    if re.match(r"no\b", t, re.I) and re.match(r"(no|just|only)\b", nxt, re.I) and len(t.split()) <= 8:
        warns.append(f"pivot 'No X. No/Just/Only Y': {x[:60]!r} / {nxt[:40]!r}")
for pat, nm in ((r",\s+not\s", "X, not Y"), (r"\bnone of\b", "None of"), (r"\bnothing about\b", "Nothing about"),
                (r"\brather than\b", "rather than"), (r"\binstead of\b", "instead of")):
    for m in re.finditer(pat, prose, re.I):
        warns.append(f"rhetorical contrast {nm}: {ctx(m)!r}")

# process words and stat blocks
for pw in (r"story book", r"storybook", r"\bstudio\b", r"pipeline", r"beat sheet", r"\bcanon\b", r"\bPOV\b", r"\barc\b", r"\bchapter\b"):
    for m in re.finditer(pw, prose, re.I):
        fails.append(f"process word {pw!r}: {ctx(m)!r}")
for m in re.finditer(r"\b\d+(\.\d+)?\s?K\b|\btier\b|\bstat(s)?\b", prose):
    fails.append(f"stat-block: {ctx(m)!r}")

# raw named emotions in narration (outside quoted speech): warn
narr = re.sub(r'"[^"]*"', '""', prose)
emo = r"\b(worried|frustrated|hopeful|jealous|shocked|disgusted|afraid|fear(ed|ful)?|scared|terrified|angry|anger|furious|sad(ness)?|grief|guilt(y)?|ashamed|shame|anxious|anxiety|nervous|happy|joy(ful)?|lonely|loneliness|relieved|relief|sorrow|dread|panic(ked)?|horror|horrified)\b"
for m in re.finditer(emo, narr, re.I):
    warns.append(f"named emotion in narration: {narr[max(0,m.start()-40):m.end()+30]!r}")

# Studio prose-style-linter warnings (line editor must clear these or justify)
lint = [
 (r"\b(he|she|they|kaito) (saw|heard|noticed|realized|realised|wondered|watched|could see|could hear|felt that)\b", "filter word"),
 (r"\b(suddenly|very|really|somehow|slightly|a bit|began to|started to|just)\b", "filler"),
 (r"breath (he|she) didn't know|blood (ran|turned) cold|knuckles (turned|went) white|smirk|heart (hammered|pounded|raced)|shiver ran|let out a breath", "cliche"),
 (r"\b\w+ly\b(?=,? (he|she) said)|\b(said|asked|muttered|whispered) \w+ly\b", "adverbial tag"),
]
for pat, nm in lint:
    for m in re.finditer(pat, narr, re.I):
        warns.append(f"LINT {nm}: {narr[max(0,m.start()-35):m.end()+25]!r}")

# 7-word overlap, four tokenizers
def toks(text):
    t = text.lower()
    return {
        "apos-break": re.findall(r"[^\W_]+", t),
        "apos-inside": re.findall(r"[^\W_]+(?:['\u2019][^\W_]+)*", t),
        "apos-stripped": re.findall(r"[^\W_]+", t.replace("'", "").replace("\u2019", "")),
        "apos-token": re.findall(r"[^\W_]+|['\u2019]", t),
    }
def grams(tl, n=7):
    return {tuple(tl[i:i + n]) for i in range(len(tl) - n + 1)}

mine = toks(prose)
files = []
for d in corpus_dirs:
    files += glob.glob(os.path.join(d, "*.md"))
mynum = re.search(r"chapter-?0*(\d+)", os.path.basename(a.file), re.I)
def keep(f):
    b = os.path.basename(f)
    if os.path.abspath(f) == os.path.abspath(a.file): return False
    if os.path.dirname(os.path.abspath(f)).endswith("arc-01") and not re.match(r"chapter-\d+-(draft-v\d+|final)\.md$", b): return False
    n = re.search(r"chapter-?0*(\d+)", b, re.I)
    if mynum and n and n.group(1) == mynum.group(1): return False
    return True
files = [f for f in files if keep(f)]
overlaps = 0
for f in files:
    other = open(f, encoding="utf-8").read()
    body = "\n".join(p for p in re.split(r"\n\s*\n", other) if not p.lstrip().startswith("#"))
    ot = toks(body)
    for k in mine:
        common = grams(mine[k]) & grams(ot[k])
        for g in sorted(common)[:3]:
            overlaps += 1
            warns.append(f"7-word overlap [{k}] with {os.path.basename(f)}: {' '.join(g)!r}")

print(json.dumps({"file": a.file, "sha256": hashlib.sha256(raw).hexdigest(), "words": words,
                  "max_paragraph_words": maxp, "corpus_files": len(files),
                  "fails": fails, "warns": warns, "verdict": "FAIL" if fails else "PASS"}, indent=1, ensure_ascii=False))
sys.exit(1 if fails else 0)
