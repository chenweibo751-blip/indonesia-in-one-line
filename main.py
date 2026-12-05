#!/usr/bin/env python3
"""Indonesia in One Line — make.fun entry.

Writes one vivid sentence pitching Indonesia to the world to
<output_dir>/entry.txt (UTF-8, 211 characters, within the 1-280 gate).

I/O directories come from MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR,
falling back to /input and /output.
"""

import os
import stat

SENTENCE = (
    "From Bromo's smoking crater at dawn to Bali's turquoise surf by noon, "
    "Indonesia serves up jungle temples, fiery rendang and the warmest "
    "smiles on earth \u2014 17,000 islands, one unforgettable trip. "
    "Book your ticket."
)


def main() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    _ = input_dir  # This entry needs no input files.

    os.umask(0o022)
    os.makedirs(output_dir, exist_ok=True)
    os.chmod(output_dir, 0o755)

    text = SENTENCE
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"

    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
