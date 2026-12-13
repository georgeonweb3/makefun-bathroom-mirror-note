#!/usr/bin/env python3
"""Sticky note for a bathroom mirror, printed by a tiny program.

The joke needs two beats in one breath. Beat one sounds like the
affirmation card somebody tapes above the sink. Beat two notices
what the mirror actually shows this morning. Put together, the
note flatters you and roasts you before the tap stops running.

Running this file always produces that same single line. The
program/v1 grader collects it from entry.txt under /output, a
person running it in a terminal sees it on stdout, and a local
proof run can redirect the file with MAKEFUN_OUTPUT_DIR.
"""

import os
import sys

# Seventy-six characters in total: short enough to read while
# brushing your teeth, long enough for both beats to land.
MIRROR_NOTE = (
    "Reminder: you're loved, you're capable, "
    "and there's toothpaste on your chin."
)


def swallow_grader_inputs():
    """Read whatever /input holds so no pipe is left dangling.

    The note never changes with the input. Draining the files
    simply mirrors how a well-behaved batch program behaves
    when a harness hands it a folder of cases.
    """
    folder = "/input"
    if not os.path.isdir(folder):
        return
    for name in sorted(os.listdir(folder)):
        candidate = os.path.join(folder, name)
        if os.path.isfile(candidate):
            with open(candidate, "rb") as stream:
                stream.read()


def swallow_piped_stdin():
    """Drain stdin, but only if bytes are already waiting.

    Checking with select first matters: an interactive shell
    keeps stdin open forever, and blocking on it would hang
    a program whose whole job takes a millisecond.
    """
    if sys.stdin.isatty():
        return
    import select

    ready, _, _ = select.select([sys.stdin], [], [], 0.1)
    if ready:
        sys.stdin.read()


def deliver(note):
    """Write the note to entry.txt and echo it to stdout."""
    payload = note + "\n"
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(destination, exist_ok=True)
        target = os.path.join(destination, "entry.txt")
        with open(target, "w", encoding="utf-8", newline="\n") as stream:
            stream.write(payload)
    except OSError:
        # A read-only output folder should not silence the note;
        # stdout below still carries the full entry.
        pass
    sys.stdout.write(payload)


def main():
    swallow_grader_inputs()
    swallow_piped_stdin()
    # The gate in one glance: one line, no embedded newline,
    # and the exact length the tournament winner measured.
    assert "\n" not in MIRROR_NOTE
    assert len(MIRROR_NOTE) == 76
    deliver(MIRROR_NOTE)


if __name__ == "__main__":
    main()
