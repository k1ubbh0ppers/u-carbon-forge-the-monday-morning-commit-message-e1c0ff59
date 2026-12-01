#!/usr/bin/env python3
"""The Monday Morning Commit Message.

One sentence, in the voice of a git commit message, explaining why
production broke on Monday morning. Validates the line against the
gate (1-200 characters, non-blank, single line) and writes it to
/output/entry.txt with no trailing newline. Deterministic, no network.

The joke: the deploy itself was fine, the break comes from a cron job
that took one look at the weekend backlog and quit on the spot.
"""

import os

ENTRY = "fix(prod): Monday's deploy was fine until the cron job woke up, saw the weekend's backlog, and filed for early retirement"


def main() -> None:
    line = ENTRY.strip()
    assert line, "entry must not be blank"
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, f"entry must be 1-200 characters, got {len(line)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
