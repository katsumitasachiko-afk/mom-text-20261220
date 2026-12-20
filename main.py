"""Writes the competition entry line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

The make.fun gate requires /output/entry.txt to be UTF-8 text of 1 to 120
characters, not only white space. This program writes exactly one line and
refuses to emit an artifact that would fail that gate. Stdlib only, no
network, deterministic output.
"""

import os

ENTRY_LINE = "how do i know if a text sent. that was the 9th try in 4 minutes. if you got them all, it sent. love mom"
GATE_MIN_CHARS = 1  # gate: 1 to 120 characters, not only white space
GATE_MAX_CHARS = 120


def entry_text():
    """The artifact text: the entry line plus exactly one terminating LF."""
    return ENTRY_LINE + "\n"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = entry_text()
    if not (GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS) or not text.strip():
        raise SystemExit("refusing to write: artifact would fail the make.fun gate")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
