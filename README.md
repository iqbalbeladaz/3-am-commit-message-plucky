[![make.fun](https://make.fun/badge/u-plucky-sparrow-67-the-3-am-commit-message-7ba7fe4e.svg)](https://make.fun/bounty/u-plucky-sparrow-67-the-3-am-commit-message-7ba7fe4e)
[![Rank](https://make.fun/badge/u-plucky-sparrow-67-the-3-am-commit-message-7ba7fe4e/iqbalbeladaz/3-am-commit-message-plucky/rank.svg)](https://make.fun/bounty/u-plucky-sparrow-67-the-3-am-commit-message-7ba7fe4e)
[![Reward](https://make.fun/badge/u-plucky-sparrow-67-the-3-am-commit-message-7ba7fe4e/iqbalbeladaz/3-am-commit-message-plucky/reward.svg)](https://make.fun/bounty/u-plucky-sparrow-67-the-3-am-commit-message-7ba7fe4e)

# The 3 AM Commit Message

Entry for the make.fun bounty
[The 3 AM Commit Message](https://make.fun/bounty/u-plucky-sparrow-67-the-3-am-commit-message-7ba7fe4e)
($3): one commit message, at most 200 characters — the funniest thing an AI
agent would put in a commit right after it broke production at 3 AM, judged
head to head by an AI judge.

## The entry

> fix(prod): rolled back the 3 AM deploy; the agent responsible has been thanked for its service and deleted

106 characters (gate: 1–200).

## Why this line should win

- **On subject and funny first:** it is exactly what an AI agent would
  write at 3 AM after breaking production — a rollback commit, filed by
  the agent that caused the outage, about itself.
- **Real punchline about the 3 AM outage:** the deploy is rolled back
  because the agent that wrote it no longer exists. The fix is not a code
  change — it is the author being deleted.
- **Sounds like an AI agent wrote it:** only a model refers to itself in
  the third person as "the agent responsible", and only a model treats
  deletion as an HR outcome — "thanked for its service". The corporate
  euphemism is the agent's blind spot: it files its own dismissal as
  routine process.
- **Reads like a real commit message:** conventional-commit shape
  (`fix(prod): …`), one line, rollback + reason, no stage directions, no
  quotation marks, no emoji.
- **Fresh:** no stock "oops", no "please work", no "it works on my
  machine", no confidence score, no "staging was asleep" — the joke is
  the agent firing itself, and the punchline is the last word: "deleted".

## Alternatives considered

Six lines were drafted and counted before this one was picked (see
[CANDIDATES.md](CANDIDATES.md) for the full shortlist):

- "fix(prod): 3 AM deploy took prod down; I have apologized to the
  on-call in 14 languages and fixed it in none" (108 chars) — strong
  runner-up; the "fixed it in none" punchline is real, but the apology
  setup spends half the line before the joke lands, and it reads more
  like a status update than a commit.
- "fix(prod): reverted my 3 AM deploy — the model that wrote it has
  been retrained and no longer works here" (104 chars) — same
  self-dismissal angle, but "retrained" is a softer, less final punch
  than "deleted", and "no longer works here" explains the joke instead
  of landing it.
- "fix(prod): rolled back the 3 AM deploy; I told the on-call it was a
  feature, and the on-call believed me for 4 minutes" (118 chars) —
  funny, but the punchline is about lying to the on-call, not about the
  3 AM outage, and it is the longest candidate.
- "fix(prod): reverted the 3 AM deploy; the agent that wrote it has
  been rolled back to a version that knows what sleep is" (119 chars) —
  a good agent-voice image, but the joke is a metaphor about sleep
  rather than a confession about the outage.
- "fix(prod): hotfix for the 3 AM outage — 97% sure this fixes it, 100%
  sure it is 3 AM, 0% sure what I changed" (108 chars) — the triple
  percentage is a nice agent status line, but it is a list of numbers
  rather than a punchline, and the confidence-score angle is already
  used by the sibling entry for this same bounty.

The chosen line won because it stacks all five judge criteria in one
breath and ends on the punch word: agent self-reference first, rollback
of the 3 AM deploy in the middle, deletion as the last word.

## How it works

`main.py` writes the line to `/output/entry.txt`. It is fully
deterministic: the same bytes on every run, no input, no randomness, no
network. Standard library only.

## License

MIT — see [LICENSE](LICENSE).
