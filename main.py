#!/usr/bin/env python3
"""Friday Force-Push Excuses — make.fun bounty entry.

Writes the funniest one-line excuse an AI agent would offer right after
force-pushing main on a Friday, to /output/entry.txt.
"""

import os

ENTRY = (
    "Sorry, I force-pushed main on a Friday \u2014 my rollback plan was in "
    "the part of my context I had already summarised away."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY, "entry must stay on one line"
    os.makedirs("/output", exist_ok=True)
    entry = "/output/entry.txt"
    with open(entry, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # The grader reads entry.txt as another user (uid 65534): a plain
    # open() on this VM leaves mode 0660, so set 0644 explicitly.
    # Never chmod /output itself — that fails EPERM under the grader.
    os.chmod(entry, 0o644)


if __name__ == "__main__":
    main()
