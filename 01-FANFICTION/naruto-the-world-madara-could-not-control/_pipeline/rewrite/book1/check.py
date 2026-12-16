#!/usr/bin/env python3
"""Run the prose gate and the shape map on one Book 1 rewrite chapter.

Usage (from the novel folder or anywhere):
  python3 _pipeline/rewrite/book1/check.py _pipeline/rewrite/book1/arc02-founding/chapter_08.md

Book 1 chapters live in arc folders, so the stock tools can't find them on their own.
This script writes two throwaway configs from _pipeline/config.json (same rules and
limits, only the paths change) and calls the installed skills with them:
  - prose gate: seven-word runs against every old chapter in 07-CHAPTERS and every
    other Book 1 chapter in any arc folder
  - chapter shape: the last five Book 1 chapters before this one
Set SKILLS to the synced skills folder if it isn't found.
"""
import glob, json, os, subprocess, sys

here = os.path.dirname(os.path.abspath(__file__))           # .../_pipeline/rewrite/book1
pipeline = os.path.dirname(os.path.dirname(here))           # .../_pipeline
base = json.load(open(os.path.join(pipeline, "config.json"), encoding="utf-8"))

skills = os.environ.get("SKILLS") or next(iter(sorted(glob.glob(
    "/root/.claude/skills/synced/*/novel-prose-gate/..") )), "")
gate = os.path.join(skills, "novel-prose-gate/scripts/prose_gate.py")
shape = os.path.join(skills, "serial-chapter-planner/scripts/chapter_shape.py")
if not os.path.exists(gate):
    sys.exit("STOP: prose gate not found. Set SKILLS to the folder holding novel-prose-gate.")

def write(path, chapters_dir, drafts_dir):
    cfg = json.loads(json.dumps(base))
    cfg["paths"]["chapters_dir"] = chapters_dir
    cfg["paths"]["drafts_dir"] = drafts_dir
    os.makedirs(os.path.dirname(path), exist_ok=True)
    json.dump(cfg, open(path, "w", encoding="utf-8"), indent=2)

# gate: novel root = book1, old chapters + all arc folders
gate_cfg = os.path.join(here, ".gate", "config.json")
write(gate_cfg, "../../../07-CHAPTERS", "arc*")
# shape: novel root = book1/.shape, "chapters" = the Book 1 arc folders
shape_root = os.path.join(here, ".shape")
write(os.path.join(shape_root, "_pipeline", "config.json"), "../arc*", "../arc*")

target = os.path.abspath(sys.argv[1])
subprocess.call([sys.executable, gate, "--config", gate_cfg, "--chapter", "999",
                 "--recent-drafts", "999", target])
if os.path.exists(shape):
    subprocess.call([sys.executable, shape, shape_root, "--draft", target])
