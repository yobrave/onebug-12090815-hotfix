"""Friday 5 PM hotfix commit line for make.fun bounty u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1."""

import json
import os
import pathlib
import sys

SLUG = "u-cukimbekk-friday-5-pm-hotfix-the-sharpest-one-line-c23aa1b1"
MAX_CHARS = 100
TAG = "hotfix-1209c"


def source_path():
    return pathlib.Path(__file__).resolve().parent / "entry.txt"


def load_commit_line(path):
    data = path.read_bytes()
    text = data.decode("utf-8")
    return " ".join(text.split())


def check_line(line):
    problems = []
    if len(line) == 0:
        problems.append("nothing staged")
    if len(line) > MAX_CHARS:
        problems.append("over the 100-character gate")
    return problems


def place(line):
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    folder = pathlib.Path(base)
    folder.mkdir(parents=True, exist_ok=True)
    handle = folder / "entry.txt"
    with open(handle, "w", encoding="utf-8", newline="\n") as stream:
        stream.write(line + "\n")
    return handle


def main():
    path = source_path()
    line = load_commit_line(path)
    problems = check_line(line)
    if problems:
        print(json.dumps({"status": "blocked", "slug": SLUG, "problems": problems}))
        return 1
    handle = place(line)
    size = handle.stat().st_size
    print(json.dumps({"status": "ok", "slug": SLUG, "tag": TAG, "chars": len(line), "bytes": size, "path": str(handle)}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
