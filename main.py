#!/usr/bin/env python3
"""Bathroom Mirror Note - deterministic single-file entry.

Writes the gated one-liner (76 chars, single line, UTF-8) to
/output/entry.txt for the program/v1 grader. Reads and ignores any
/input files; stdin/argv fallback prints the same text to stdout.
MAKEFUN_OUTPUT_DIR overrides the output directory for local proof runs.
"""
import os
import sys

TEXT = "Reminder: you're loved, you're capable, and there's toothpaste on your chin."


def main():
    # Consume grader inputs if present; the entry text is fixed.
    try:
        if os.path.isdir("/input"):
            for name in sorted(os.listdir("/input")):
                path = os.path.join("/input", name)
                if os.path.isfile(path):
                    with open(path, "rb") as handle:
                        handle.read()
    except Exception:
        pass
    try:
        # Drain piped stdin only when data is already waiting, so an
        # open-but-idle stdin can never hang the entry.
        if not sys.stdin.isatty():
            import select
            if select.select([sys.stdin], [], [], 0.1)[0]:
                sys.stdin.read()
    except Exception:
        pass

    # Gate: exactly one line, single trailing newline on output.
    # TEXT is 76 chars; keep it that way.
    assert "\n" not in TEXT and len(TEXT) == 76
    out = TEXT + "\n"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w",
                  encoding="utf-8", newline="\n") as handle:
            handle.write(out)
    except Exception:
        pass
    sys.stdout.write(out)


if __name__ == "__main__":
    main()
