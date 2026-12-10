#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes exactly one line (at most 199 characters) to entry.txt: the
'your session has expired, please log in again' notice, rewritten as
funny and as painful as possible. The line is also printed to stdout
for convenience, but the file is what the scorer reads.

Output directory: MAKEFUN_OUTPUT_DIR when set, else /output when it
exists and is writable, else the system temp directory. The fallback
is never "." — the grader runs with cwd="/" (read-only) and no env
var, so writing to "." would die with Permission denied.
"""

import os
import sys
import tempfile

LINE = (
    "Your session expired mid-sentence. Your unsaved work is gone, "
    "and the login screen now wants a verification code from the same "
    "phone it just kicked out."
)


def output_dir() -> str:
    """Pick a writable output directory, never the current directory."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output"
    return tempfile.gettempdir()


def main() -> int:
    if len(LINE) > 199:
        print(f"error: line is {len(LINE)} characters, over the 199 limit",
              file=sys.stderr)
        return 1
    if not LINE.strip():
        print("error: line is empty", file=sys.stderr)
        return 1

    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
