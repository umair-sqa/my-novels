#!/usr/bin/env python3
"""Says how far chapters of New Wolf World have got, and what stops them. When a record is missing or two disagree, it says no.

    python3 12-STUDIO/tools/release_gate.py 1-30             report only
    python3 12-STUDIO/tools/release_gate.py 1-30 --lock      copy a whole arc to 07-CHAPTERS/, if nothing stops it
    python3 12-STUDIO/tools/release_gate.py 1-30 --publish   ask about outside acceptance and Umair's approval. Copies nothing
    python3 12-STUDIO/tools/release_gate.py --outline 4      ask whether anything unresolved stops Arc 4 from being outlined
    python3 12-STUDIO/tools/release_gate.py --selftest       prove that it refuses what it should refuse

Four different things, and none of them stands in for another:
  1. MECHANICAL PASS          check_book.py finds nothing.
  2. AI EDITORIAL PASS        an AI that didn't write it read all of this exact file and passed it, its own report says the same,
                              and no blocker or major that touches the chapter, its arc or the book is unresolved.
  3. OUTSIDE ACCEPTANCE       somebody outside the writing sessions has read these exact files and said yes.
  4. AUTHOR'S APPROVAL        Umair has said that these exact files may go up.

A lock needs 2 for a whole arc, all four kinds of review, one read of the whole arc in order, and the state update. A locked
copy is never overwritten. What this can't prove: that two reader names are two minds (it prints "independence unverified"), or
that nobody retyped the hashes in the records after changing a chapter. Only the history in git shows that.
"""
import json, re, shutil, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from check_book import ARCS, LAST, LOCKED, current, everything as mechanical, problems, sha  # noqa: E402

STUDIO = HERE.parent
SEVERITY = ["opportunity", "minor", "major", "blocker"]
STOPS = {"major", "blocker"}
DONE = {"verified", "closed", "rejected"}
LIFE = DONE | {"detected", "confirmed", "fix proposed", "partly fixed", "fixed", "accepted"}
LEVELS = {"chapter", "arc", "book", "plan", "tools", "publication"}
JUDGE = r"(?:Reader|Auditor) \d+"
NEEDS = ("id", "severity", "first_severity", "lifecycle", "scope", "what", "evidence", "verifier", "depends_on", "changes", "acceptance")
GONE, NOT_GONE = r"GONE|FIXED|VERIFIED|CLOSED", r"PARTLY|NOT FIXED|STILL THERE|NOT GONE|OPEN|REOPENED"
HASHES_FROM = 34  # every report from this number on has to name the hash of each file, and the ID of each finding it rules on
# Settled by readers who worked with their own labels and not with our IDs. Only these may lean on such a report, and the list is closed.
OLD_RULINGS = set("""NWW-CHR-007 NWW-CHR-009 NWW-CHR-010 NWW-CHR-011 NWW-CHR-012 NWW-CON-014 NWW-CON-021 NWW-CON-022 NWW-CON-023 NWW-CON-024 NWW-CON-025 NWW-CON-026 NWW-MEC-008 NWW-PAC-001 NWW-PAC-006 NWW-PAC-007 NWW-REV-006 NWW-REV-007 NWW-REV-008""".split())
CODE, VERDICTS = r"NWW-[A-Z]{3}-\d{3}", ("GONE", "FIXED", "PARTLY", "NOT FIXED", "STILL THERE")
WRITERS = ("Claude, writing session",)
REVIEWS = ("continuity", "development", "cold", "character", "read-through", "state update")
NOT_OUTSIDE = r"claude|opus|sonnet|haiku|fable|anthropic|reader|auditor|writer|writing|session|umair|assistant|gate"


def ints(x, low, high):
    return isinstance(x, list) and bool(x) and all(type(n) is int and low <= n <= high for n in x)


def record_problems(log, reports):
    """Records that aren't filled in as they should be. A hold in a form that this script can't read must never look like silence.
    reports: file name to its text."""
    out, hexa = [], lambda h: isinstance(h, str) and re.fullmatch(r"[0-9a-f]{64}", h) is not None  # noqa: E731
    number = lambda n: type(n) is int and 1 <= n <= LAST  # noqa: E731
    known = lambda x: all(o.get("severity") in SEVERITY for o in x.get("open", []))  # noqa: E731
    for k, x in enumerate(log.get("chapters", []), 1):
        good = (number(x.get("chapter")) and hexa(x.get("sha256")) and x.get("read") in ("full", "part") and x.get("verdict") in ("pass", "hold") and known(x)
                and re.fullmatch(r"Reader \d+ \(\w+, separate session\)", x.get("reader", "")) and x.get("writer") in WRITERS
                and re.fullmatch(r"reader-\d+\.json", x.get("report", "")) and all(v is None or (isinstance(v, str) and re.fullmatch(r"\S+", v)) for v in (x.get("session_id"), x.get("writer_session_id"))))
        out += [] if good else [f"signoffs.json, row {k}: something in it isn't in the agreed form"]
    for kind in ("outside", "author"):
        for k, x in enumerate(log.get(kind, []), 1):
            c = x.get("chapters")
            good = (x.get("name", "").strip() and x.get("verdict") in ("yes", "no") and x.get("words") and x.get("source") and (kind == "outside" or x["name"] == "Umair")
                    and isinstance(c, dict) and c and all(str(n) in {str(i) for i in range(1, LAST + 1)} and hexa(h) for n, h in c.items()))
            out += [] if good else [f"signoffs.json, {kind}, row {k}: something in it isn't in the agreed form"]
    for name, text in reports.items():
        m = re.fullmatch(r"(reader|auditor)-(\d+)(?:-[a-z0-9-]+)?\.(md|json)", name)
        if not m:
            out.append(f"{name}: not a name for a report")
            continue
        new = int(m[2]) >= HASHES_FROM
        if m[3] == "json":
            data = json.loads(text)
            bad = [x.get("chapter") for x in data.get("chapters", []) if not number(x.get("chapter")) or str(x.get("verdict")).lower() not in ("pass", "hold") or not known(x)
                   or (not hexa(x.get("sha256")) if new or "sha256" in x else False)]
            bad += [x.get("id") for x in data.get("rulings", []) if x.get("verdict") not in VERDICTS or (new and not re.fullmatch(CODE, str(x.get("id"))))]
            out += [f"{name}: can't read what it says about {b}" for b in bad]
        elif new:
            for line in text.splitlines():
                if re.match(r"[^A-Za-z|]*(?:NWW-)?[A-Z]{3}-\d{3}\b", line):
                    out.append(f"{name}: a ruling belongs in a table, one row for each ID: {line[:60]}")
                cells = [c.strip().strip("*`").strip() for c in line.strip().strip("|").split("|")] if line.strip().startswith("|") else []
                if any(re.search(r"[A-Z]{3}-\d{3}", c) for c in cells) and not (len(cells) > 2 and re.fullmatch(CODE, cells[0]) and cells[1] in VERDICTS and not any(c in VERDICTS for c in cells[2:])):
                    out.append(f"{name}: can't read this ruling: {line[:70]}")
            if m[1] == "reader" and not any(re.fullmatch(rf"reader-{m[2]}(?:-[a-z0-9-]+)?\.json", n) for n in reports):
                out.append(f"{name}: a reader's report needs its .json, or a hold in it can't be seen")
    return out


def register_problems(findings, history=None, said=lambda who, quote, i, smaller=False: True):
    """What is wrong with the findings register itself. Anything here stops everything."""
    if not findings:
        return ["the findings register is missing or empty"]
    out, ids = [], [f.get("id") for f in findings]
    out += [f"{i} is in the register twice" for i in sorted({i for i in ids if ids.count(i) > 1})]
    if history is not None:
        written = set(re.findall(r"\bNWW-[A-Z]{3}-\d{3}\b", history))
        out += [f"{i} is in 11-FINDINGS.md and not in the register" for i in sorted(written - set(ids))]
        out += [f"{i} is in the register and not in 11-FINDINGS.md" for i in sorted(set(ids) - written)]
    for f in findings:
        i = f.get("id")
        gaps = [k for k in NEEDS if k not in f]
        if gaps:
            out.append(f"{i}: no {', '.join(gaps)}")
            continue
        if f["severity"] not in SEVERITY or f["first_severity"] not in SEVERITY:
            out.append(f"{i}: unknown severity")
            continue
        scope = f["scope"]
        out += [f"{i}: unknown lifecycle '{f['lifecycle']}'"] if f["lifecycle"] not in LIFE else []
        out += [f"{i}: unknown scope"] if scope.get("level") not in LEVELS else []
        out += [f"{i}: it doesn't say which chapters, or one of them isn't a chapter of this book"] if scope.get("level") == "chapter" and not ints(scope.get("chapters"), 1, LAST) else []
        out += [f"{i}: it doesn't say which arc, or there is no such arc"] if scope.get("level") == "arc" and not ints([scope.get("arc")], 1, len(ARCS)) else []
        out += [f"{i}: it doesn't say before which arc"] if scope.get("level") == "plan" and not ints([scope.get("before_arc")], 1, 9) else []
        out += [f"{i}: no evidence"] if not f["evidence"].strip() else []
        out += [f"{i}: it depends on {d}, which isn't here" for d in f["depends_on"] if d not in ids]
        serious = STOPS & {f["severity"], f["first_severity"]}
        judges = f["verifier"]
        if serious and f["lifecycle"] in DONE:
            out += [f"{i}: resolved, and nobody but the writer has said so"] if not judges else []
            told = {x.get("by"): x.get("quote", "") for x in f.get("rulings", [])}
            out += [f"{i}: '{j}' can't resolve it. That takes a reader or an auditor, and the words in their report that say it is gone" for j in judges
                    if not re.fullmatch(JUDGE, j) or not told.get(j) or not said(j, told[j], i)]
        if SEVERITY.index(f["severity"]) < SEVERITY.index(f["first_severity"]):
            steps = [c for c in f["changes"] if c.get("to") == f["severity"] and c.get("why") and re.fullmatch(JUDGE, c.get("by", "")) and c.get("quote") and said(c["by"], c["quote"], i, True)]
            out += [f"{i}: made smaller, with no reason from an independent reader"] if not steps else []
        if serious and f["lifecycle"] == "accepted" and f["severity"] in STOPS:
            a = f["acceptance"] or {}
            out += [f"{i}: a serious problem accepted, and not by Umair in his own words"] if a.get("by") != "Umair" or not a.get("words") else []
    return out


def unresolved(findings, chapter=None, arc=None, level_only=None):
    """Blockers and majors that nothing has settled, for a chapter, for outlining an arc, or of one kind (tools, publication)."""
    out = []
    for f in findings:
        if f.get("severity") not in STOPS or f.get("lifecycle") in DONE or (f.get("lifecycle") == "accepted" and (f.get("acceptance") or {}).get("by") == "Umair"):
            continue
        s = f.get("scope", {})
        level = s.get("level")
        home = next((a for a, _, x, y in ARCS if chapter and x <= chapter <= y), None)
        hit = chapter is not None and (level not in LEVELS or level == "book" or (level == "arc" and s.get("arc") == home) or (level == "chapter" and chapter in s.get("chapters", [])))
        hit = hit or (arc is not None and level == "plan" and s.get("before_arc", 0) <= arc)
        hit = hit or (level_only is not None and level == level_only)
        out += [f"{f['severity']} {f['id']} is {f['lifecycle']}: {f['what']}"] if hit else []
    return out


def editorial(data, chapter, signoffs, reports):
    """What stops the AI pass for this exact file, leaving the register aside. An empty list means nothing does."""
    out = [f"mechanical: {p}" for p in problems(data.decode("utf-8"))]
    mine = [s for s in signoffs if s["chapter"] == chapter]
    if not mine:
        return out + ["nobody has signed it off"]
    exact = [s for s in mine if s["sha256"] == sha(data)]
    if not exact:
        return out + ["stale: the text isn't the one that was signed off"]
    last = exact[-1]
    session = lambda name: re.sub(r"\W+", " ", re.sub(r"\(.*?\)", "", name)).strip().lower()  # noqa: E731
    who = re.match(r"Reader (\d+)\b", last["reader"])
    if not who or re.search(r"writer|writing", last["reader"], re.I) or re.search(rf"\breader {who[1]}\b", last["writer"], re.I) or session(last["reader"]) == session(last["writer"]) or (last.get("session_id") and last.get("session_id") == last.get("writer_session_id")):
        out.append("signed off by the session that wrote it, or by nobody with a reader's number")
    out += ["the reader didn't read the whole chapter"] if last["read"] != "full" else []
    out += ["the reader put it on hold"] if last["verdict"].lower() != "pass" else []
    out += [f"open {o['severity']} in the sign-off: {o['what']}" for o in last["open"] if o["severity"].lower() in STOPS]
    number = lambda name: int((re.match(r"(?:reader|auditor)-(\d+)[.-]", name) or [0, 0])[1])  # noqa: E731
    said = reports.get(last.get("report", ""), {}).get(chapter)
    out += ["the report belongs to another reader"] if who and number(last.get("report", "")) != int(who[1]) else []
    if said is None:
        out.append("no evidence: the reader's own report isn't there, or doesn't mention this chapter")
    else:
        out += [f"the sign-off says {last['verdict']} and the report says {said['verdict']}"] if said["verdict"] != last["verdict"].lower() else []
        out += ["the report was written in the session that wrote the chapter"] if said.get("session_id") and said["session_id"] == last.get("writer_session_id") else []
        out += ["the report has a serious problem open"] if any(o["severity"].lower() in STOPS for o in said.get("open", [])) else []
        out += ["the report is about a different file"] if said.get("sha256", sha(data)) != sha(data) else []
        out += ["the report doesn't name the hash of the file"] if number(last["report"]) >= HASHES_FROM and "sha256" not in said else []
    for name, rows in reports.items():
        row = rows.get(chapter)
        if row and name != last.get("report") and number(name) >= number(last.get("report", "")) and row.get("sha256", sha(data)) == sha(data):
            serious = any(o["severity"].lower() in STOPS for o in row.get("open", []))
            if row["verdict"] != "pass" or serious:
                out.append(f"a later report, {name}, {'puts this chapter on hold' if row['verdict'] != 'pass' else 'has a serious problem open'}"
                           + ("" if "sha256" in row else ". It doesn't say which version it read, so it counts"))
    return out


def arc_evidence(arc, reviews, exists, hashes):
    """The four kinds of review, the read-through and the state update. Missing or out of date counts as no."""
    out, rows = [], reviews.get(str(arc), {})
    for kind in REVIEWS:
        r = rows.get(kind)
        if not r or not r.get("evidence"):
            out.append(f"Arc {arc}: no evidence of the {kind}")
        elif not all(exists(e) for e in r["evidence"]):
            out.append(f"Arc {arc}: the evidence for the {kind} isn't in the folder")
        elif r.get("text") != hashes:
            out.append(f"Arc {arc}: the {kind} was done on other wording than the current text")
    return out


def acceptance(kind, records, hashes):
    """3 and 4. A yes counts only for the exact files it was given for, and a later no from the same person takes it back."""
    last = {}  # (who, chapter): the hash they said yes to, or None for a no
    for r in records:
        who = " ".join(str(r.get("name", "")).split()).lower()
        if kind == "author" and who != "umair":
            continue
        yes = r.get("verdict") == "yes"
        # A yes needs a whole record. A no counts however badly it is written down.
        if yes and not (r.get("words") and r.get("source")):
            continue
        if yes and kind == "outside" and (not who or re.search(NOT_OUTSIDE, who) or r.get("kind") not in ("person", "other AI")):
            continue
        for n in hashes:
            if yes and str(n) in r.get("chapters", {}):
                last[who, n] = r["chapters"][str(n)]
            elif not yes and (not r.get("chapters") or str(n) in r["chapters"] or n in r["chapters"]):
                last[who, n] = None
    if None in last.values():
        return ["OUTSIDE ACCEPTANCE: the last word from somebody outside is no" if kind == "outside" else "AUTHOR'S APPROVAL: Umair's last word on these files is no"]
    if any(all(last.get((who, n)) == h for n, h in hashes.items()) for who, _ in last):
        return []
    return ["OUTSIDE ACCEPTANCE: nobody outside the writing sessions has accepted these files" if kind == "outside" else "AUTHOR'S APPROVAL: Umair hasn't approved these files"]


def chosen(word):
    m = re.fullmatch(r"(\d+)-(\d+)", word or "")
    if not m or not 1 <= int(m[1]) <= int(m[2]) <= LAST:
        return None
    return range(int(m[1]), int(m[2]) + 1)


def lock_problem(chapters):
    """A lock is for whole arcs. Part of one is refused."""
    whole = [a for a, _, x, y in ARCS if x in chapters and y in chapters]
    covered = {n for a, _, x, y in ARCS if a in whole for n in range(x, y + 1)}
    return [] if whole and covered == set(chapters) else ["a lock is for a whole arc, from its first chapter to its last"]


def load(name, empty):
    f = STUDIO / name
    try:
        return json.loads(f.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return empty


def merged(rows):
    """One row for each chapter. When a report has two, the worse one counts."""
    out = {}
    for r in rows:
        r = {**r, "verdict": str(r.get("verdict", "hold")).strip().lower(), "chapter": int(r["chapter"])}
        old = out.get(r["chapter"])
        if old:
            r = {**old, **r, "open": old.get("open", []) + r.get("open", []), "verdict": "pass" if (old["verdict"], r["verdict"]) == ("pass", "pass") else "hold"}
        out[r["chapter"]] = r
    return out


def read_reports():
    out = {}
    for f in (STUDIO / "reader-reports").glob("*.json"):
        data = json.loads(f.read_text(encoding="utf-8"))
        out[f.name] = merged([{**r, "session_id": r.get("session_id", data.get("session_id"))} for r in data.get("chapters", [])])
    return out


def rulings(text, is_json):
    """(label, verdict, whole line) for each ruling in a report. The verdict is a cell of its own, never a word in a sentence."""
    if is_json:
        data = json.loads(text)
        return [(x["id"], x["verdict"].upper(), f"{x['id']} | {x['verdict']} | {x.get('severity_now', '')} | {x.get('quote', '')}") for x in data.get("rulings", []) if x.get("id") and x.get("verdict")]
    out = []
    for line in text.splitlines():
        cells = [c.strip().strip("*").strip() for c in line.strip().strip("|").split("|")] if line.strip().startswith("|") else []
        verdict = next((c for c in cells[1:] if re.match(rf"(?:{NOT_GONE}|{GONE})\b", c)), None)
        out += [(cells[0], verdict, line)] if verdict else []
    return out


def names(label, i):
    return re.search(rf"(?<![A-Z])(?:NWW-)?{re.escape(i[4:])}(?!\d)", label) is not None


def settled(reports, who, quote, i, smaller=False):
    """Does this reader's report say it? reports: {(kind, number): rulings}. The newest report that names the ID has the last word."""
    kind, number = who.lower().split()
    mine, key = reports.get((kind, int(number)), []), lambda verdict: bool(re.fullmatch(GONE, verdict))  # noqa: E731
    if len(quote.strip()) < 8:
        return False
    if smaller:
        small = lambda line: re.search(r"\bminor\b", line, re.I) and not re.search(r"\b(?:not|no longer|n't) minor|\bmajor\b|\bblocker\b", line, re.I)  # noqa: E731
        later = [line for k, rows in reports.items() if k[1] >= int(number) and k != (kind, int(number)) for label, _, line in rows if names(label, i)]
        return all(small(x) for x in later) and any(names(label, i) and quote in line and small(line) for label, _, line in mine)
    naming = sorted(((k[1], verdict) for k, rows in reports.items() for label, verdict, _ in rows if names(label, i)), key=lambda x: x[0])
    if naming and not all(key(v) for n, v in naming if n == naming[-1][0]):
        return False
    return any(quote in line and (key(verdict) or (i in OLD_RULINGS and verdict.startswith("GONE"))) and (names(label, i) or (i in OLD_RULINGS and int(number) < HASHES_FROM))
               for label, verdict, line in mine)


def all_rulings():
    out = {}
    for f in (STUDIO / "reader-reports").iterdir():
        m = re.match(r"(reader|auditor)-(\d+)[.-]", f.name)
        if m and f.suffix in (".md", ".json"):
            out.setdefault((m[1], int(m[2])), []).extend(rulings(f.read_text(encoding="utf-8"), f.suffix == ".json"))
    return out


def report_check():
    reports = all_rulings()
    return lambda who, quote, i, smaller=False: settled(reports, who, quote, i, smaller)


def is_file(name):
    """Evidence is a reader's report, or the state file of an arc."""
    f = (STUDIO / name).resolve()
    return f.is_file() and f.stat().st_size > 200 and ((f.parent == STUDIO / "reader-reports" and re.match(r"(?:reader|auditor)-\d+", f.name) is not None) or re.fullmatch(r"ARC-\d\d-STATE\.md", f.name) is not None)


def records():
    findings = load("findings.json", {}).get("findings", [])
    history = STUDIO / "11-FINDINGS.md"
    broken = register_problems(findings, history.read_text(encoding="utf-8") if history.exists() else "", report_check())
    log = load("signoffs.json", {"chapters": []})
    odd = record_problems(log, {f.name: f.read_text(encoding="utf-8") for f in (STUDIO / "reader-reports").iterdir() if f.is_file()})
    if odd:  # nothing is read from records that can't be trusted
        return findings, broken + odd, {"chapters": []}, {}
    return findings, broken, log, read_reports()


def states():
    """Chapter number to (state, whether a locked copy is current), for the register."""
    findings, broken, log, reports = records()
    out = {}
    for n, (_, f) in current().items():
        data, copy = f.read_bytes(), LOCKED / f"CHAPTER-{n:04d}.md"
        ai = "AI pass" if not (broken or editorial(data, n, log["chapters"], reports) or unresolved(findings, n)) else "Held"
        out[n] = (ai, "none" if not copy.exists() else "same text" if sha(copy.read_bytes()) == sha(data) else "older text")
    return out


def selftest():
    good = ("# Chapter 1: Test\n\n" + "\n\n".join(["word " * 50] * 41)).encode()
    s = {"chapter": 1, "sha256": sha(good), "reader": "Reader 5 (Claude, separate session)", "writer": "Claude, writing session", "read": "full", "verdict": "pass", "open": [], "report": "reader-5.json"}
    says = {"reader-5.json": {1: {"verdict": "pass", "open": []}}}
    f = {"id": "NWW-CON-001", "severity": "major", "first_severity": "major", "lifecycle": "detected", "scope": {"level": "chapter", "chapters": [1]}, "what": "x",
         "evidence": "a quote", "verifier": [], "depends_on": [], "changes": [], "acceptance": None}
    done = {**f, "lifecycle": "closed", "verifier": ["Reader 5"], "rulings": [{"by": "Reader 5", "quote": "It is gone now"}]}
    small = {**f, "severity": "minor"}
    ed = lambda data=good, log=(s,), rep=says: editorial(data, 1, list(log), rep)  # noqa: E731
    reg, un = register_problems, unresolved
    ev = {"1": {k: {"evidence": ["x"], "text": {"1": "a"}} for k in REVIEWS}}
    arc = lambda e, h={"1": "a"}, there=True: arc_evidence(1, e, lambda _: there, h)  # noqa: E731
    yes = {"name": "Sana", "kind": "person", "verdict": "yes", "words": "Yes", "source": "a letter", "chapters": {"1": "a"}}
    umair = {**yes, "name": "Umair"}
    def says_so(text, n=40, newer="", smaller=False):
        there = {("auditor", n): rulings(text, False), ("auditor", 50): rulings(newer, False)}
        return [] if settled(there, f"Auditor {n}", "It has gone now", "NWW-PKG-009", smaller) else ["no"]
    row = {**s, "sha256": "a" * 64}
    rec = lambda name="reader-40.json", rep=None, **kw: record_problems({"chapters": [{**row, **kw}]}, {name: rep} if rep is not None else {})  # noqa: E731
    vote = lambda kind="outside", **kw: record_problems({kind: [{**yes, "chapters": {"1": "a" * 64}, **kw}]}, {})  # noqa: E731
    late = lambda **kw: rec(rep=json.dumps({"chapters": [{"chapter": 5, "verdict": "hold", "sha256": "a" * 64, **kw}]}))  # noqa: E731
    note = lambda line: rec("auditor-40.md", line)  # noqa: E731
    cases = [
        ("a row in good form", rec(), False), ("a chapter written as a word", rec(chapter="5"), True), ("half a hash", rec(sha256="abc"), True), ("a hash in capitals", rec(sha256="A" * 64), True),
        ("a writer nobody has heard of", rec(writer="unknown"), True), ("a reader who is a drafting session", rec(reader="Reader 40 (Claude, drafting session)"), True), ("a session ID with a space", rec(session_id="q "), True),
        ("a report in good form", late(), False), ("a hold with no hash", late(sha256=None), True), ("a verdict nobody knows", late(verdict="maybe"), True), ("a report with an odd name", rec("Reader-40.json", "{}"), True),
        ("a reader's report with no .json", rec("reader-40.md", "| 5 | HOLD |"), True),
        ("a ruling in good form", note("| NWW-CON-032 | FIXED | yes |"), False), ("partly fixed, in small letters", note("| NWW-CON-032 | Partly fixed | no |"), True), ("still open", note("| NWW-CON-032 | STILL OPEN | no |"), True),
        ("two verdicts in one row", note("| NWW-CON-032 | FIXED | NOT FIXED | no |"), True), ("a ruling outside the table", note("- NWW-CON-032: NOT FIXED"), True), ("an ID in the second cell", note("| 1 | NWW-CON-032 | NOT FIXED | no |"), True),
        ("a vote in good form", vote(), False), ("a no for chapters 1-30", vote(verdict="no", chapters={"1-30": "a" * 64}), True), ("a no with no name", vote(verdict="no", name=""), True), ("a no from Umair under another name", vote("author", name="Umair K", verdict="no"), True),
        ("the report's session is the writer's", ed(log=[{**s, "writer_session_id": "q"}], rep={"reader-5.json": {1: {"verdict": "pass", "session_id": "q"}}}), True),
        ("a clean chapter", ed(), False), ("no sign-off", ed(log=()), True),
        ("a stale hash, one letter changed", ed(good.replace(b"word", b"ward", 1)), True),
        ("the writer under the same name", ed(log=[{**s, "reader": s["writer"]}]), True),
        ("the writer under an alias of the same session", ed(log=[{**s, "reader": "claude writing-session (reader)"}]), True),
        ("reader and writer with one session ID", ed(log=[{**s, "session_id": "q", "writer_session_id": "q"}]), True),
        ("only skimmed", ed(log=[{**s, "read": "part"}]), True), ("on hold", ed(log=[{**s, "verdict": "hold"}]), True),
        ("a later hold in the sign-offs", ed(log=[s, {**s, "verdict": "hold"}]), True),
        ("a later hold that is only in a report", ed(rep={**says, "reader-6.json": {1: {"verdict": "hold"}}}), True),
        ("a later pass with a blocker open", ed(rep={**says, "reader-6.json": {1: {"verdict": "pass", "open": [{"severity": "blocker", "what": "x"}]}}}), True),
        ("a later report that says fail", ed(rep={**says, "reader-6.json": {1: {"verdict": "fail"}}}), True), ("a second file from the same reader, on hold", ed(rep={**says, "reader-5-b.json": {1: {"verdict": "hold"}}}), True),
        ("a Blocker with a capital", ed(log=[{**s, "open": [{"severity": "Blocker", "what": "x"}]}]), True), ("the writer with a reader's number", ed(log=[{**s, "reader": "Reader 5 (Claude, writing session)"}]), True),
        ("a reader named as the writer too", ed(log=[{**s, "writer": "Reader 5 (Claude)", "reader": "Reader 5, separate"}]), True),
        ("a hold in an auditor's report", ed(rep={**says, "auditor-6.json": {1: {"verdict": "hold"}}}), True),
        ("the first of two rows says hold", ed(rep={"reader-5.json": merged([{"chapter": 1, "verdict": "hold"}, {"chapter": 1, "verdict": "pass"}])}), True),
        ("the writer under a new name", ed(log=[{**s, "reader": "Claude (the writer)"}]), True), ("a report that belongs to somebody else", ed(log=[{**s, "reader": "Reader 99"}]), True),
        ("a new report without hashes", ed(log=[{**s, "reader": "Reader 40", "report": "reader-40.json"}], rep={"reader-40.json": {1: {"verdict": "pass"}}}), True),
        ("an open major in the sign-off", ed(log=[{**s, "open": [{"severity": "major", "what": "x"}]}]), True),
        ("an open minor in the sign-off", ed(log=[{**s, "open": [{"severity": "minor", "what": "x"}]}]), False),
        ("no report", ed(rep={}), True), ("the report says hold", ed(rep={"reader-5.json": {1: {"verdict": "hold"}}}), True),
        ("the report has a blocker open", ed(rep={"reader-5.json": {1: {"verdict": "pass", "open": [{"severity": "Blocker", "what": "x"}]}}}), True),
        ("the report names another hash", ed(rep={"reader-5.json": {1: {"verdict": "pass", "sha256": "0"}}}), True),
        ("too short, though signed", ed(good[:3000], [{**s, "sha256": sha(good[:3000])}]), True),
        ("a register that is missing", reg([]), True), ("a good register", reg([f], "NWW-CON-001"), False),
        ("the same ID twice", reg([f, f]), True), ("an ID only in the history", reg([f], "NWW-CON-001 NWW-CON-002"), True),
        ("an ID only in the register", reg([f], ""), True), ("an unknown lifecycle", reg([{**f, "lifecycle": "done-ish"}]), True),
        ("an unknown severity", reg([{**f, "severity": "big"}]), True), ("no evidence", reg([{**f, "evidence": " "}]), True),
        ("a missing field", reg([{k: v for k, v in f.items() if k != "scope"}]), True), ("depends on nothing", reg([{**f, "depends_on": ["NWW-CON-009"]}]), True),
        ("a major closed by a reader", reg([done]), False), ("a major closed by nobody", reg([{**done, "verifier": []}]), True),
        ("a major closed by the writer", reg([{**done, "verifier": ["Claude, writing session"]}]), True),
        ("a major closed by a reader whose report doesn't say so", reg([done], None, lambda *_: False), True),
        ("a major closed with no quote from the report", reg([{**done, "rulings": []}]), True),
        ("a report that says gone", says_so("| PKG-009 | FIXED | It has gone now |"), False), ("a report that says partly", says_so("| PKG-009 | PARTLY | It has gone now |"), True),
        ("open, though the writer says FIXED", says_so("| PKG-009 | OPEN | It has gone now, the writer says FIXED |"), True), ("a report about another finding", says_so("| PKG-008 | FIXED | It has gone now |"), True),
        ("an old report that doesn't name the ID", says_so("| the drain | GONE | It has gone now |", n=5), True), ("an empty report", says_so(""), True),
        ("fixed, and a newer report says partly", says_so("| PKG-009 | FIXED | It has gone now |", newer="| PKG-009 | PARTLY | no |"), True),
        ("made smaller by a line about something else", says_so("| PKG-008 | PARTLY | It has gone now, minor |", smaller=True), True), ("made smaller, and a newer report says major", says_so("| PKG-009 | PARTLY | It has gone now, minor |", newer="| PKG-009 | STILL THERE | major again |", smaller=True), True),
        ("made smaller by name", says_so("| PKG-009 | PARTLY | It has gone now, minor |", smaller=True), False),
        ("an arc written as a word", reg([{**f, "scope": {"level": "arc", "arc": "1"}}]), True), ("an arc that isn't there", reg([{**f, "scope": {"level": "arc", "arc": 9}}]), True),
        ("a chapter written as a word", reg([{**f, "scope": {"level": "chapter", "chapters": ["7"]}}]), True), ("Chapter 700", reg([{**f, "scope": {"level": "chapter", "chapters": [700]}}]), True),
        ("a major rejected by the writer", reg([{**done, "lifecycle": "rejected", "verifier": ["writer"]}]), True),
        ("a major made minor in silence", reg([small]), True),
        ("a major made minor by the writer", reg([{**small, "changes": [{"to": "minor", "by": "writer", "why": "it's fine"}]}]), True),
        ("a major made minor by a reader, with a reason", reg([{**small, "changes": [{"to": "minor", "by": "Reader 5", "why": "it holds", "quote": "minor now"}]}]), False),
        ("the same, with no words from the report", reg([{**small, "changes": [{"to": "minor", "by": "Reader 5", "why": "it holds"}]}]), True),
        ("a major accepted by the writer", reg([{**f, "lifecycle": "accepted", "acceptance": {"by": "writer", "words": "ok"}}]), True),
        ("a major that is only in the register", un([f], 1), True), ("the same one, for another chapter", un([f], 2), False),
        ("a book-wide major", un([{**f, "scope": {"level": "book"}}], 77), True), ("an arc-wide major", un([{**f, "scope": {"level": "arc", "arc": 1}}], 30), True),
        ("partly fixed", un([{**f, "lifecycle": "partly fixed"}], 1), True), ("fixed, and nobody has checked", un([{**f, "lifecycle": "fixed"}], 1), True),
        ("a fix that is only proposed", un([{**f, "lifecycle": "fix proposed"}], 1), True), ("closed", un([done], 1), False),
        ("a problem with the scripts", un([{**f, "scope": {"level": "tools"}}], level_only="tools"), True), ("a problem with publishing", un([{**f, "scope": {"level": "publication"}}], level_only="publication"), True),
        ("a plan that Arc 6 needs, for Arc 6", un([{**f, "scope": {"level": "plan", "before_arc": 6}}], arc=6), True),
        ("the same, for Arc 4", un([{**f, "scope": {"level": "plan", "before_arc": 6}}], arc=4), False),
        ("all the reviews of an arc", arc(ev), False), ("a missing kind of review", arc({"1": {k: v for k, v in ev["1"].items() if k != "character"}}), True),
        ("no state update", arc({"1": {**ev["1"], "state update": {}}}), True), ("a review of older wording", arc(ev, {"1": "b"}), True),
        ("evidence that isn't in the folder", arc(ev, there=False), True),
        ("a whole arc", lock_problem(range(1, 31)), False), ("part of an arc", lock_problem(range(1, 21)), True), ("an arc and a bit", lock_problem(range(1, 41)), True),
        ("a good range", [] if chosen("1-30") else ["no"], False), ("a range backwards", [] if chosen("30-1") else ["no"], True),
        ("a range from 0", [] if chosen("0-30") else ["no"], True), ("a range past the end", [] if chosen("90-101") else ["no"], True), ("not a range", [] if chosen("all") else ["no"], True),
        ("an outside yes", acceptance("outside", [yes], {1: "a"}), False), ("an outside yes for older files", acceptance("outside", [yes], {1: "b"}), True),
        ("a Claude reader posing as outside", acceptance("outside", [{**yes, "name": "Reader 40 (Claude)"}], {1: "a"}), True),
        ("Umair as the outside reader", acceptance("outside", [umair], {1: "a"}), True), ("another Claude as the outside reader", acceptance("outside", [{**yes, "kind": "other AI", "name": "Opus session 40"}], {1: "a"}), True),
        ("an outside yes that doesn't say where it is from", acceptance("outside", [{**yes, "source": ""}], {1: "a"}), True), ("an outside yes, and then a no", acceptance("outside", [yes, {**yes, "verdict": "no"}], {1: "a"}), True),
        ("Umair's yes", acceptance("author", [umair], {1: "a"}), False), ("Umair's yes, and then a no with half of its record missing", acceptance("author", [umair, {"name": "umair", "verdict": "no"}], {1: "a"}), True),
        ("a no on Chapter 1, and then a yes to Chapter 2", acceptance("outside", [{**yes, "verdict": "no"}, {**yes, "chapters": {"2": "b"}}], {1: "a", 2: "b"}), True), ("Umair's yes, and then his no", acceptance("author", [umair, {**umair, "verdict": "no"}], {1: "a"}), True),
        ("a yes with no words", acceptance("outside", [{**yes, "words": ""}], {1: "a"}), True), ("somebody else approving for Umair", acceptance("author", [yes], {1: "a"}), True),
    ]
    failed = [name for name, found, refuse in cases if bool(found) != refuse]
    print(f"release_gate: {len(cases) - len(failed)} of {len(cases)} self-tests pass, {sum(r for _, _, r in cases)} of them refusals", *failed, sep="\n  ")
    return 1 if failed else 0


def main(args):
    if "--selftest" in args:
        return selftest()
    findings, broken, log, reports = records()
    for line in broken:
        print(f"REGISTER: {line}")
    if "--outline" in args:
        arc = int(args[args.index("--outline") + 1])
        stops = unresolved(findings, arc=arc)
        print(*stops, f"Arc {arc}: " + ("NOT READY TO OUTLINE" if stops or broken else "nothing serious stops the outline"), sep="\n")
        return 1 if stops or broken else 0
    chapters = chosen(next((a for a in args if a[:1].isdigit()), ""))
    if chapters is None:
        print(f"refused: give a range inside 1-{LAST}, the smaller number first")
        return 2
    book = current()
    if any(n not in book for n in chapters):
        print("refused: a chapter is missing")
        return 2
    hashes = {n: sha(book[n][1].read_bytes()) for n in chapters}
    machine = mechanical()[0]
    for line in machine:
        print(f"MECHANICAL: {line}")
    whole, passed = {}, 0
    for n in chapters:
        own, shared = editorial(book[n][1].read_bytes(), n, log["chapters"], reports), unresolved(findings, n)
        passed += not own and not shared
        for line in own:
            print(f"Chapter {n}: {line}")
        for line in shared:
            whole.setdefault(line, []).append(n)
    for line, where in whole.items():
        print(f"UNRESOLVED, {len(where)} chapters ({where[0]}{'-' + str(where[-1]) if len(where) > 1 else ''}): {line}")
    arcs = [a for a, _, x, y in ARCS if x <= chapters[-1] and y >= chapters[0]]
    evidence = []
    for a, _, x, y in ARCS:
        if a in arcs:
            evidence += arc_evidence(a, load("arc-reviews.json", {}), is_file, {str(n): sha(book[n][1].read_bytes()) for n in range(x, y + 1)})
    print(*evidence, sep="\n")
    copies = {n: LOCKED / f"CHAPTER-{n:04d}.md" for n in chapters}
    old = [n for n, t in copies.items() if t.exists() and sha(t.read_bytes()) != hashes[n]]
    held = [n for n, t in copies.items() if t.exists() and n not in old]
    gate, going_up = unresolved(findings, level_only="tools"), unresolved(findings, level_only="publication")
    for line in gate:
        print(f"THE REVIEW SYSTEM ITSELF: {line}")
    ready = not machine and not broken and not evidence and not gate and passed == len(chapters)
    if old:
        print(f"LOCKED COPIES THAT ARE OUT OF DATE: {old}")
    if held and not ready:
        print(f"LOCKED COPIES ON HOLD: {len(held)}. The text is the current one, and it no longer has an AI pass. Nothing was overwritten")
    print(f"1. mechanical pass: {'yes' if not machine else 'NO'}")
    print(f"2. AI editorial pass: {passed} of {len(chapters)} chapters. Independence unverified: every reader so far is a Claude session, and no session IDs were kept")
    outside, author = (acceptance(k, log.get(k, []), hashes) for k in ("outside", "author"))
    print(f"3. outside acceptance: {'yes, as the record says. A name proves nothing' if not outside else 'NO'}\n4. author's approval: {'yes' if not author else 'NO'}")
    if "--publish" in args:
        ok = ready and not going_up and not outside and not author and not old and len(held) == len(chapters)
        print(*going_up, *outside, *author, "READY TO PUBLISH" if ok else "HOLD FOR PUBLICATION", sep="\n")
        return 0 if ok else 1
    print("NOT READY TO LOCK" if not ready else "READY TO LOCK")
    if "--lock" in args:
        why = lock_problem(chapters) + ([f"these chapters are locked with other wording: {old}. A locked copy is never overwritten"] if old else []) + ([] if ready else ["something above stops it"])
        if why:
            print(*[f"refused: {w}" for w in why], sep="\n")
            return 1
        LOCKED.mkdir(exist_ok=True)
        for n, target in copies.items():
            if not target.exists():
                shutil.copyfile(book[n][1], target)
        print(f"locked {len(copies)} chapters. Add them to protected.sha256")
    return 0 if ready else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
