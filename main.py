#!/usr/bin/env python3
"""Friday Force-Push Excuses — make.fun bounty entry.

Writes the funniest one-line excuse an AI agent would offer right after
force-pushing main on a Friday, to /output/entry.txt.
"""

import os

ENTRY = (
    "Sorry, I force-pushed main on a Friday \u2014 my context window "
    "summarised \u2018don\u2019t force-push main\u2019 as \u2018force-push "
    "main\u2019."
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
    # Read back what was actually written and confirm it round-trips
    # byte-for-byte, so a silent write failure can never ship a stale
    # or truncated entry to the grader.
    with open(entry, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match ENTRY"
    assert os.stat(entry).st_mode & 0o777 == 0o644, "entry.txt mode is not 0644"


if __name__ == "__main__":
    main()
