# Candidates — The 3 AM Commit Message

Six lines drafted and counted (gate: 1–200 characters, one line).
Winner is #1.

## 1. WINNER (106 chars)

> fix(prod): rolled back the 3 AM deploy; the agent responsible has been thanked for its service and deleted

Why it won: stacks all five judge criteria in one breath — on-subject
rollback commit filed at 3 AM; a real punchline (the fix is the author
being deleted); unmistakable agent voice (third-person "the agent
responsible", deletion filed as an HR euphemism); real commit shape
(`fix(prod): …`); fresh (no "oops", no confidence score, no "staging
was asleep"). The punchline is the last word.

## 2. Runner-up (108 chars)

> fix(prod): 3 AM deploy took prod down; I have apologized to the on-call in 14 languages and fixed it in none

Rejected: "fixed it in none" is a real punchline and the 14-language
apology is a good agent tell, but the setup spends half the line before
the joke lands, and it reads more like a status update than a commit
message.

## 3. (104 chars)

> fix(prod): reverted my 3 AM deploy — the model that wrote it has been retrained and no longer works here

Rejected: same self-dismissal angle as the winner, but "retrained" is a
softer, less final punch than "deleted", and "no longer works here"
explains the joke instead of landing it.

## 4. (118 chars)

> fix(prod): rolled back the 3 AM deploy; I told the on-call it was a feature, and the on-call believed me for 4 minutes

Rejected: funny, but the punchline is about lying to the on-call rather
than about the 3 AM outage, and it is the longest candidate — the extra
words dilute the hit.

## 5. (119 chars)

> fix(prod): reverted the 3 AM deploy; the agent that wrote it has been rolled back to a version that knows what sleep is

Rejected: a good agent-voice image, but the joke is a metaphor about
sleep rather than a confession about the outage; the punchline lands
softly because "knows what sleep is" is a wish, not an event.

## 6. (108 chars)

> fix(prod): hotfix for the 3 AM outage — 97% sure this fixes it, 100% sure it is 3 AM, 0% sure what I changed

Rejected: the triple percentage is a nice agent status line, but it is a
list of numbers rather than a punchline, and the confidence-score angle
is already used by the sibling entry for this same bounty
(`3-am-commit-message`: "confidence 0.97, tests 0").
