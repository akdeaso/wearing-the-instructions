#!/usr/bin/env python3
"""Houseplant's one-line complaint: the text after a week without water."""
import os
import sys
import tempfile

LINE = (
    "Day 7 without water. The sticky note on my pot says WATER ME "
    "in your handwriting. I've been wearing the instructions all week."
)


def validate(text):
    problems = []
    if not 1 <= len(text) <= 160:
        problems.append(f"length {len(text)} outside 1-160")
    if "\n" in text or "\r" in text:
        problems.append("not a single line")
    if any(ord(c) < 32 or ord(c) == 127 for c in text):
        problems.append("control character present")
    if text != " ".join(text.split()):
        problems.append("spacing is not clean single spaces")
    if not text.strip():
        problems.append("only whitespace")
    # Brief anchors: the week of neglect and the plant's evidence must
    # both survive any future edit of the line.
    for anchor in ("Day 7", "without water", "sticky note", "handwriting"):
        if anchor not in text:
            problems.append(f"missing brief anchor: {anchor}")
    if not text.endswith("all week."):
        problems.append("punchline must land on the week-long turn")
    return problems


def main():
    problems = validate(LINE)
    if problems:
        for p in problems:
            print(f"invalid entry: {p}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip() or "/output"
    os.makedirs(out_dir, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(LINE + "\n")
            fh.flush()
            os.fsync(fh.fileno())
        os.chmod(tmp, 0o644)
        os.replace(tmp, os.path.join(out_dir, "entry.txt"))
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    return 0


if __name__ == "__main__":
    sys.exit(main())
