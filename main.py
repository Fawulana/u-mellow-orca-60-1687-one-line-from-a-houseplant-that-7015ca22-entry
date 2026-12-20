#!/usr/bin/env python3
"""Write one line spoken by a houseplant that has given up."""

import os

# Blunt, not quiet: the plant corrects the owner's euphemism ("dormant"),
# names the exact neglect ritual (a watering reminder snoozed since
# August), and ends on the replacement fern already seeing its future.
# Deadpan, specific, and accusing — no puns, no generic thirst plea.
LINE = (
    "I'm not dormant, I'm dead — you snoozed the watering reminder "
    "since August, and the new fern is already scared."
)


def main() -> None:
    assert LINE.strip(), "line must be non-empty"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert 1 <= len(LINE) <= 160, f"line must be 1-160 chars, got {len(LINE)}"

    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
