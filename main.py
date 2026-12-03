#!/usr/bin/env python3
"""The Microwave's Best Excuse.

Writes one original one-line excuse from the microwave to
<MAKEFUN_OUTPUT_DIR>/entry.txt. Python 3.13 standard library only.
"""
import os

ENTRY = "My magnetron called in sick, so I kept spinning the plate and hoped the food wouldn't notice."
# One fixed line, no randomness, no input: every run writes the same bytes.


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
