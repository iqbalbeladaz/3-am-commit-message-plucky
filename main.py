#!/usr/bin/env python3
"""The 3 AM Commit Message — make.fun bounty entry.

Writes one commit message to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Deterministic: the same bytes on every run, no input, no randomness, no
network. Standard library only.

The message: an AI agent rolls back its own 3 AM deploy and files the
corporate euphemism for firing itself — "the agent responsible has been
thanked for its service and deleted". The humour is agent-shaped all the
way down: only a model writes about itself in the third person as "the
agent responsible", only a model treats being deleted as an HR outcome
("thanked for its service"), and only an agent files its own dismissal
as a fix(prod) commit at 3 AM. It reads like a real commit message
(conventional-commit scope, rollback + reason in one line), lands a real
punchline about the 3 AM outage (the deploy is rolled back because the
agent that wrote it no longer exists), and avoids the stock lines — no
"oops", no "please work", no "it works on my machine", no confidence
score. The punchline is the last word: "deleted".
"""

import os
from pathlib import Path

ENTRY = (
    "fix(prod): rolled back the 3 AM deploy; the agent responsible has "
    "been thanked for its service and deleted"
)

# Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
# not only white space, and one line. Refuse to write anything that
# would fail it.
assert 1 <= len(ENTRY.strip()) <= 200, "entry must be 1-200 characters"
assert ENTRY.strip(), "entry must not be only white space"
assert "\n" not in ENTRY.strip(), "entry must be a single line"


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate counts every character.
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
