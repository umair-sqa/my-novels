#!/usr/bin/env python3
"""Build one EPUB from the chapters, for reading on a phone.

Usage, from book1:  python3 make_reading_copy.py FIRST LAST OUTPUT.epub
Needs pandoc. Changes no chapters. Do not commit the EPUB.
"""
import glob, re, subprocess, sys, tempfile, os

here = os.path.dirname(os.path.abspath(__file__))
first, last, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
files = {int(re.search(r"_(\d+)\.md", f)[1]): f
         for f in glob.glob(os.path.join(here, "arc*/chapter_*.md"))}
missing = [n for n in range(first, last + 1) if n not in files]
if missing:
    sys.exit(f"Missing chapters: {missing}")
parts, arc = [], None
for n in range(first, last + 1):
    folder = os.path.basename(os.path.dirname(files[n]))
    if folder != arc:
        arc = folder
        num, name = re.match(r"arc(\d+)-(.*)", folder).groups()
        parts.append(f"# Arc {int(num)}: {name.replace('-', ' ').title()}\n")
    text = open(files[n], encoding="utf-8").read().strip()
    parts.append(re.sub(r"^# ", "## ", text, count=1) + "\n")
css = "body{line-height:1.5} hr{border:0;text-align:center;margin:1.5em 0} hr:after{content:'* * *'} h1,h2{text-align:center}"
with tempfile.TemporaryDirectory() as d:
    md, st = os.path.join(d, "b.md"), os.path.join(d, "s.css")
    open(md, "w", encoding="utf-8").write("\n\n".join(parts))
    open(st, "w").write(css)
    subprocess.run(["pandoc", "-f", "markdown-yaml_metadata_block", md, "-o", out, "--toc", "--toc-depth=2",
                    "--split-level=2", f"--css={st}", "--metadata",
                    f"title=Uchiha Sovereign, chapters {first} to {last}",
                    "--metadata", "author=Umair", "--metadata", "lang=en-US"], check=True)
print(out, last - first + 1, "chapters")
