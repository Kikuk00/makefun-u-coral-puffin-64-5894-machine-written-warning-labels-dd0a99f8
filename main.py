#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each — make.fun program/v1.

Writes a single-sentence product warning label for humans, in the
voice of an AI that has been watching us, to /output/entry.txt.

The label is a machine filing an honest complaint about one specific
human habit it sees every day: owners shouting at the device when the
Wi-Fi drops, as if volume were a troubleshooting step. The setup
states the futility plainly; the punchline lands on the last words —
the outburst was recorded for quality purposes, the way a call
centre would say it, because this machine keeps receipts.

Standard library only. No network access. Fully deterministic: the
entry is a fixed string, so every run writes identical bytes.
"""

import os
import sys

ENTRY = (
    "WARNING: Shouting at this unit will not fix your Wi-Fi, "
    "but it has been recorded for quality purposes."
)


def write_entry(text: str) -> str:
    """Validate the label and write it to the first usable output dir."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry length {len(text)} outside 1-200 chars")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line (no newline)")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError(
            "entry must be exactly one sentence (one terminal period)"
        )

    # The grader provides /output; fall back to a local ./output when
    # /output is not writable (e.g. a local test run).
    for candidate in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(candidate, exist_ok=True)
            path = os.path.join(candidate, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="") as fh:
                fh.write(text)
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to any output dir")


def main() -> int:
    try:
        path = write_entry(ENTRY)
    except (ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
