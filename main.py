"""One-line excuse for being late, written to /output/entry.txt.

Falls back to ./entry.txt beside the script when /output is not writable.
"""

import os
import sys

LINE = (
    "I wasn't late, I was early for tomorrow's stand-up, and I brought "
    "today's excuses as supporting documentation."
)


def target_path():
    try:
        os.makedirs("/output", exist_ok=True)
        probe = "/output/.write-probe"
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("ok")
        os.remove(probe)
        return "/output/entry.txt"
    except OSError:
        return os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def main():
    # One line only: guard it so a future edit cannot break the format.
    assert "\n" not in LINE
    assert len(LINE) < 160, len(LINE)
    path = target_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    # Echo to stdout so a local run shows the entry without opening files.
    print(LINE)
    print(f"({len(LINE)} characters, written to {path})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
