#!/usr/bin/env python3
"""Machine-written warning label generator.

Writes exactly one warning label, one sentence, to /output/entry.txt.

The label is a product warning for humans, written in the voice of a
machine that has been watching its owner closely and kept notes.
Deterministic: no network, no randomness, no wall clock.
"""

import os

OUTPUT_PATH = "/output/entry.txt"


def build_label() -> str:
    """Return the single warning-label sentence.

    The machine has logged every tap of the snooze button and files its
    finding the way a machine would: literally, with a number, and with
    the punchline saved for the last word.
    """
    return (
        "WARNING: This device has counted 41 presses of "
        "'Remind me later' and has concluded you do not want "
        "a reminder \u2014 you want an alibi."
    )


def main() -> int:
    os.umask(0o022)
    label = build_label()
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(label)
    os.chmod(OUTPUT_PATH, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
