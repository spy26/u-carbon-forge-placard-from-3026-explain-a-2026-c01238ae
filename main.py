"""Placard from 3026: a museum wall card for a 2026 electric kettle.

Deterministic entry program for the make.fun bounty
"Placard from 3026: Explain a 2026 Household Object to Future
Archaeologists". It writes one single-sentence wall card to
entry.txt inside the directory named by MAKEFUN_OUTPUT_DIR
(default /output). No network, no model calls, no clock, no
randomness: every run writes the same bytes.
"""

import os

TEXT = (
    "Electric kettle, 2026: the Alvarez family boiled water in it "
    "at 6:40 each morning, poured it over dark coffee grounds, and "
    "drank the result standing, because the chairs were already "
    "full of laundry."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
