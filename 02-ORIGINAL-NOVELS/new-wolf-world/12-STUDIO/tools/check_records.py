#!/usr/bin/env python3
"""Checks the studio files against themselves. It only reads.

    python3 12-STUDIO/tools/check_records.py             list what is wrong
    python3 12-STUDIO/tools/check_records.py --selftest  prove that it notices what it should notice

It looks for: a clue ID used twice or badly formed, an ID that points at nothing, a missing column or an empty cell in the clue
table, a chapter that doesn't exist, a clue that pays off before it is planted, a date or weekday that doesn't fit day 1, a
journey that is too fast or too slow, sums of the 204 that don't come out, a findings table that wasn't made from the register,
and links to files that aren't there. It can't tell whether a fact is true.
"""
import datetime, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from check_book import current  # noqa: E402
from build_book import findings_table  # noqa: E402
from release_gate import register_problems, report_check  # noqa: E402

STUDIO, ROOT = HERE.parent, HERE.parent.parent
CLUE = r"\b(?:REV|SET|CLK)-\d{2}\b"
YEAR, DAY_1 = 2022, datetime.date(2022, 11, 23)  # any 365-day stretch in which November 23 is a Wednesday
PACE = {"On foot": (18, 40), "A pony": (8, 10), "An army": (8, 12), "A sledge": (15, 20)}  # miles in a day, from 01B. On foot includes some hours as a wolf
MONTHS = "January February March April May June July August September October November December".split()


def rows(text):
    """Every table row as a list of cells. Heading rows and rulers are left out."""
    lines = text.splitlines()
    for n, line in enumerate(lines):
        ruler_next = n + 1 < len(lines) and re.match(r"^\|[-| :]+\|$", lines[n + 1])
        if line.startswith("|") and not re.match(r"^\|[-| :]+\|$", line) and not ruler_next:
            yield [c.strip() for c in line.strip().strip("|").split("|")]


def chapters_in(cell):
    """Chapter numbers in a cell. "Arc 6", days, dates and counts of people are not chapters."""
    cell = re.sub(r"(?i)\barcs?\s+[\d, and]+|\bday \d+|\bJune \d+|\bJuly \d+|\babout \d+|\d+ (?:of|now|miles)|\bis \d+", " ", cell)
    return [int(n) for n in re.findall(r"(?<![\d-])\d{1,3}(?![\d-])", cell)]


def clue_table(text, chapters):
    out, seen, width = [], set(), {"REV": 10, "SET": 6, "CLK": 5}
    first, second = text.split("## 2. Who knows what")[0], text.split("## 2. Who knows what")[-1].split("## 3.")[0] if "## 2. Who knows what" in text else ""
    rest = text.replace(second, "") if second else text
    for cells in rows(rest.split("## 7. IDs that have changed")[0]):
        i = cells[0]
        if not re.fullmatch(CLUE, i):
            out += [f"clue table: '{i}' isn't an ID"] if re.match(r"(?:REV|SET|CLK)", i) else []
            continue
        out += [f"clue table: {i} is there twice"] if i in seen else []
        seen.add(i)
        out += [f"clue table: {i} has an empty cell"] if "" in cells else []
        if len(cells) != width[i[:3]]:
            out.append(f"clue table: {i} has {len(cells)} cells and should have {width[i[:3]]}")
            continue
        out += [f"clue table: {i} points at Chapter {n}, which doesn't exist" for c in cells[2:] for n in chapters_in(c) if n not in chapters and i[:3] != "CLK"]
        planted, paid = (cells[2], cells[4]) if i[:3] == "SET" else (cells[3], cells[6]) if i[:3] == "REV" else ("", "")
        if chapters_in(planted) and chapters_in(paid) and min(chapters_in(paid)) < min(chapters_in(planted)):
            out.append(f"clue table: {i} pays off in {min(chapters_in(paid))}, before it is planted in {min(chapters_in(planted))}")
    known = [c for c in rows(second) if re.match(CLUE, c[0])]
    for c in known:
        out += [f"who knows what: {c[0]} has {len(c)} cells and should have 11"] if len(c) != 11 else []
        out += [f"who knows what: {c[0]} has an empty cell"] if "" in c else []
        out += [f"who knows what: {c[0]} says '{w}'" for w in c[1:] if w and not re.match(r"(?:knows|part|wrong|-)", w)]
        out += [f"who knows what: {c[0]} isn't in section 1"] if first and c[0].split()[0] not in seen else []
    return out, seen


def calendar(text):
    out = []
    for cells in rows(text):
        m = len(cells) == 3 and re.match(r"(\w+day), (\w+) (\d+)", cells[1])
        if not m or not cells[0].isdigit():
            continue
        should = DAY_1 + datetime.timedelta(days=int(cells[0]) - 1)
        said = (m[1], m[2], int(m[3]))
        if said != (should.strftime("%A"), MONTHS[should.month - 1], should.day):
            out.append(f"calendar: day {cells[0]} says {cells[1]}, and it is {should:%A}, {MONTHS[should.month - 1]} {should.day}")
    return out


def journeys(text):
    """The miles, divided by the days, against how fast people go."""
    out = []
    for c in rows(text):
        if len(c) == 7 and c[2].isdigit() and c[3].isdigit() and c[4].isdigit():
            pace = next((v for k, v in PACE.items() if c[5].startswith(k)), None)
            if not pace:
                out.append(f"journeys: {c[0]} to {c[1]}: nobody has said how fast '{c[5]}' is")
                continue
            # Arriving on day 11 after leaving on day 9 is anything from just over two days to three.
            gap = int(c[3]) - int(c[2])
            if gap < 0 or not (int(c[4]) / (gap + 1) <= pace[1] and int(c[4]) / max(gap, 0.5) >= pace[0]):
                out.append(f"journeys: {c[0]} to {c[1]}, {c[4]} miles from day {c[2]} to day {c[3]}, doesn't fit {pace[0]} to {pace[1]} miles a day")
    return out


def the_204(ledger):
    people = [c for c in rows(ledger) if len(c) == 9 and c[0].isdigit()]
    out = [] if [int(c[0]) for c in people] == list(range(1, 205)) else ["ledger: the rows don't run from 1 to 204"]
    count = lambda n, test: sum(test(c[n]) for c in people)  # noqa: E731
    got = {"alive": count(6, lambda s: s.startswith("Alive")), "dead": count(6, lambda s: s == "Dead"), "over the water": count(6, lambda s: s == "Not found")}
    out += [] if got == {"alive": 39, "dead": 6, "over the water": 159} else [f"ledger: {got}. It should be 39, 6 and 159"]
    kinds = {k: count(1, lambda s, k=k: s == k) for k in ("Named", "Seen", "Counted")}
    said = {c[0]: int(c[1]) for c in rows(ledger) if len(c) == 2 and c[0] in kinds}
    out += [] if kinds == said else [f"ledger: the rows are {kinds}, and the sums say {said}"]
    names = [c[2] for c in people if c[1] == "Named"]
    out += [f"ledger: {n} is there twice" for n in sorted({n for n in names if names.count(n) > 1})]
    return out + [f"ledger: row {c[0]} is '{c[1]}' and the name is '{c[2]}'" for c in people if (c[1] == "Named") == (c[2] == "No name yet")]


def links(folder):
    out = []
    for f in sorted(folder.rglob("*.md")):
        if any(part in ("11-REVISION", "07-CHAPTERS", "READING-COPY", "PROPOSED-REVISION", "reader-reports") for part in f.parts):
            continue
        for target in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", f.read_text(encoding="utf-8")):
            if not re.match(r"\w+:", target) and not (f.parent / target).exists():
                out.append(f"links: {f.name} points at {target}, which isn't there")
    return out


def check():
    read = lambda name: (STUDIO / name).read_text(encoding="utf-8")  # noqa: E731
    out, clues = clue_table(read("05-REVELATION-MATRIX.md"), set(current()))
    for f in sorted(STUDIO.glob("*.md")):
        if f.name not in ("11-FINDINGS.md", "11-FINDINGS-REGISTER.md"):  # that one talks about IDs that were wrong
            out += [f"{f.name} points at {i}, which isn't in the clue table" for i in sorted(set(re.findall(CLUE, f.read_text(encoding="utf-8"))) - clues)]
    out += calendar(read("01B-TIME-TRAVEL-MONEY.md")) + journeys(read("01B-TIME-TRAVEL-MONEY.md"))
    out += the_204(read("08B-LEDGER-OF-THE-204.md"))
    out += [f"register: {p}" for p in register_problems(json.loads(read("findings.json"))["findings"], read("11-FINDINGS.md"), report_check())]
    if read("11-FINDINGS-REGISTER.md") != findings_table():
        out.append("11-FINDINGS-REGISTER.md isn't what findings.json makes. Run build_book.py")
    return out + links(ROOT)


def selftest():
    row = "| SET-01 | a | 1 | b | 9 | Paid |"
    who = "## 2. Who knows what\n| REV-01 x | " + " | ".join(["knows"] * 10) + " |\n## 3."
    ledger = (STUDIO / "08B-LEDGER-OF-THE-204.md").read_text(encoding="utf-8")
    clue = lambda t, n=range(1, 101): clue_table(t, set(n))[0]  # noqa: E731
    cases = [
        ("a good clue row", clue(row), False), ("the same ID twice", clue(row + "\n" + row), True), ("an empty cell", clue("| SET-01 | a | 1 | | 9 | Paid |"), True),
        ("a missing column", clue("| SET-01 | a | 1 | 9 | Paid |"), True), ("a broken ID", clue("| SET-1 | a | 1 | b | 9 | Paid |"), True),
        ("a chapter that doesn't exist, where it is planted", clue(row.replace("| 1 |", "| 480 |")), True), ("the same, where it pays off", clue(row.replace("| 9 |", "| 480 |")), True),
        ("a clue that pays off before it is planted", clue(row.replace("| 1 |", "| 12 |")), True),
        ("a row of who knows what with a gap", clue(who.replace("| knows |", "|  |", 1)), True), ("a letter that nobody explains", clue(who.replace("| knows |", "| Y |", 1)), True),
        ("a good date", calendar("| 30 | Thursday, December 22 | x |"), False), ("a wrong weekday", calendar("| 30 | Friday, December 22 | x |"), True),
        ("a wrong date", calendar("| 30 | Thursday, December 23 | x |"), True), ("a date past the end of February", calendar("| 99 | Wednesday, February 29 | x |"), True),
        ("a good journey", journeys("| A | B | 9 | 11 | 55 | On foot | 9 |"), False), ("a journey that is too fast", journeys("| A | B | 9 | 11 | 155 | On foot | 9 |"), True),
        ("a journey that is too slow", journeys("| A | B | 9 | 39 | 55 | On foot | 9 |"), True), ("a journey backwards", journeys("| A | B | 11 | 9 | 55 | On foot | 9 |"), True),
        ("the ledger as it is", the_204(ledger), False), ("one row missing", the_204(ledger.replace("| 50 | Named", "| 5x | Named", 1)), True),
        ("one of the dead alive", the_204(ledger.replace("| Dead |", "| Alive, at Highmark |", 1)), True), ("one person in two rows", the_204(ledger.replace("| Marrit |", "| Ketta |", 1)), True),
        ("a counted row called named", the_204(ledger.replace("| Counted | No name yet", "| Named | No name yet", 1)), True), ("a sum that is wrong", the_204(ledger.replace("| Counted | 153 |", "| Counted | 154 |")), True),
    ]
    failed = [name for name, found, notice in cases if bool(found) != notice]
    print(f"check_records: {len(cases) - len(failed)} of {len(cases)} self-tests pass", *failed, sep="\n  ")
    return 1 if failed else 0


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(selftest())
    wrong = check()
    print(*wrong, f"{len(wrong)} problems in the records", sep="\n")
    sys.exit(1 if wrong else 0)
