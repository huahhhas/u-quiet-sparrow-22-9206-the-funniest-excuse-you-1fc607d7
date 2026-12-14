"""The Funniest Excuse You Overslept With.

Writes one oversleeping excuse to /output/entry.txt.
"""

import os

ENTRY = (
    "I dreamed I'd already done my whole shift, so when I woke up "
    "I was expecting overtime pay, not a warning."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 120 characters, not only white space.
    assert ENTRY.strip() and len(ENTRY) <= 120, len(ENTRY)
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
