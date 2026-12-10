#!/usr/bin/env python3
"""Check one chapter against its novel's _pipeline/config.json. Exit 1 on any FAIL.

Standard library only (Python 3.8+).

Usage:  python3 style_check.py <chapter_or_draft.md> [--chapter N] [--config path]

* The config is the _pipeline/config.json nearest ABOVE the chapter, so every check is
  scoped to its own novel. With --config, the chapter must sit inside that novel's folder.
* --chapter defaults to the number in the file name (needed for before_chapter rules).
* Prints JSON: novel, file, sha256 of the exact bytes, words, rates, fails, warns, verdict.
"""
import os, re, sys, json, hashlib, argparse

ap = argparse.ArgumentParser()
ap.add_argument("file")
ap.add_argument("--chapter", type=int, default=0)
ap.add_argument("--config")
a = ap.parse_args()


def find_cfg(p):
    d = os.path.dirname(os.path.abspath(p))
    while d != os.path.dirname(d):
        c = os.path.join(d, "_pipeline", "config.json")
        if os.path.exists(c):
            return c
        d = os.path.dirname(d)
    sys.exit("no _pipeline/config.json found above the chapter: run novel-setup (discover.py) first")


cfg_path = os.path.abspath(a.config or find_cfg(a.file))
novel_root = os.path.dirname(os.path.dirname(cfg_path))
if not os.path.abspath(a.file).startswith(novel_root + os.sep):
    sys.exit(f"STOP: {a.file} is not inside {novel_root}; one novel per run")
with open(cfg_path, encoding="utf-8") as fh:
    cfg = json.load(fh)
st = cfg["style"]

chapter = a.chapter
if not chapter:
    m = re.search(r"(?i)(?:^|[^a-z])ch(?:apter)?[\s_.\-]*0*(\d{1,4})(?!\d)", os.path.basename(a.file))
    chapter = int(m.group(1)) if m else 0

with open(a.file, "rb") as fh:
    raw = fh.read()
s = raw.decode("utf-8")
words = len(s.split())
k = max(words, 1) / 1000
fails, warns, rates = [], [], {}


def ctx(m):
    return s[max(0, m.start() - 30):m.end() + 30].replace("\n", " ")


for L in st.get("limits_per_1k", []):
    v = len(re.findall(L["regex"], s, re.I)) / k
    rates[L["name"]] = round(v, 2)
    if v > L["max"]:
        fails.append(f'{L["name"]} {v:.2f}/1k > {L["max"]}')
for M in st.get("max_count", []):
    c = len(re.findall(M["regex"], s, 0 if M.get("case") else re.I))
    if c > M["max"]:
        fails.append(f'{M["name"]} {c} > {M["max"]}')
if words < st.get("min_words", 0):
    fails.append(f'words {words} < {st["min_words"]}')
elif words < st.get("target_words", 0):
    warns.append(f'words {words} < target {st["target_words"]}')
for p in st.get("process_words", []):
    for m in re.finditer(p, s):
        warns.append(f"process word? {ctx(m)!r}")


def applies(R):
    if not chapter:
        return True
    if R.get("before_chapter") and chapter >= R["before_chapter"]:
        return False
    if R.get("from_chapter") and chapter < R["from_chapter"]:
        return False
    return True


for R in cfg.get("rules", []):
    if not applies(R):
        continue
    for m in re.finditer(R["regex"], s, 0 if R.get("case") else re.I):
        (fails if R.get("level") == "fail" else warns).append(f'{R["id"]}: {ctx(m)!r}')
for sent in re.split(r"(?<=[.!?…])[\"”’)]*\s+", s):
    for R in cfg.get("sentence_rules", []):
        if applies(R) and all(re.search(x, sent) for x in R["all"]):
            (fails if R.get("level") == "fail" else warns).append(f'{R["id"]}: {sent.strip()[:120]!r}')

print(json.dumps({"novel": cfg["novel"], "file": a.file, "chapter": chapter,
                  "sha256": hashlib.sha256(raw).hexdigest(), "words": words,
                  "rates_per_1k": rates, "fails": fails, "warns": warns,
                  "verdict": "FAIL" if fails else "PASS"}, indent=2, ensure_ascii=False))
sys.exit(1 if fails else 0)
