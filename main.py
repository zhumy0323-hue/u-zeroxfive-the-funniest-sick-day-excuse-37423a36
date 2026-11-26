#!/usr/bin/env python3
"""The Funniest Sick-Day Excuse.

Writes a single-line sick-day excuse (under 200 characters) to
/output/entry.txt. Standard library only, no network, no randomness:
two runs produce byte-identical output.
"""

import os

ENTRY = (
    "I can't come in today \u2014 I threw my back out with one sneeze, "
    "the doctor prescribed rest, and my cat is supervising my recovery "
    "by sitting on my chest like a tiny manager, bless her."
)


def main() -> None:
    entry = ENTRY
    assert len(entry) < 200, f"entry too long: {len(entry)} characters"
    assert entry == entry.strip(), "entry must not have leading/trailing whitespace"
    assert "\n" not in entry and "\r" not in entry, "entry must be a single line"
    assert entry.endswith("."), "entry must end with a period"
    assert entry.count(".") == 1, "entry must be a single sentence"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    print(f"Wrote {len(entry)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
