# The sentences that leave the repository

Written by `evals/refresh_public_sentences.py` from `evals/public-numbers.json`;
`tests/test_public_sentences.py` fails when this file disagrees with that
snapshot. These are the six places on the operator's LinkedIn profile that
state the tree's numbers. After a landing that moves the numbers, run the
script with `--write --as-of <date>` and paste each sentence over the one on
the profile, whole. Nothing here reaches LinkedIn by itself. "Four external
review rounds" counts the rounds with a published results page (rounds 1 and
2 have one each; rounds 3 and 3B share one), not every round the project has
run. "Ten model families" counts the reviewers' families across those rounds
as the fixture files name them: five in round 1, nine in round 2, and none new
in rounds 3 and 3B.

As of: 21 December 2026

## 1. Headline

AI Evaluation · Red Teaming · Audio Annotation | Creator of SecondSignal, a public AI-safety gate (4,208 tests) | 6 yrs 9 mos on confidential cases for the State of Oregon

## 2. About, the paragraph that begins "Public since"

Public since 10 September 2026: github.com/THerigstad/SecondSignal. Architecture, decision records, review rounds, 4,208 tests, and an invitation: try to get a synthetic test case past the gate and file it as an issue, no real people. I'd rather it break there than fail with a human on the other end.

## 3. Experience, SecondSignal, the paragraph that begins "On the record"

On the record as of 21 December 2026: 4,208 tests (4,141 passing, 50 documented gaps, 17 recorded dissents, all named); 693 evaluation cases, 300 of them fixtures returned by outside reviewers and kept byte for byte; four external review rounds across ten model families, with every disagreement logged with its reasoning rather than settled by head count; a machine-checked register of every design decision; a fail-closed crisis gate over normalized text in English and Spanish; and a public failures ledger that records every model wipeout, cheat and miscount the project has caught, my own included. Released under MIT for the code and CC BY-NC-ND 4.0 for the characters.

## 4. Experience, SecondSignal, the description of the attached GitHub link

The repository: routing, the fail-closed crisis gate, 4,208 tests, four external review rounds with their fixtures kept verbatim, every design decision on a machine-checked register, and the failures ledger.

## 5. Featured, the repository card's description

The policy layer of a seven-voice companion system, public: routing, a fail-closed crisis gate, 4,208 tests, four external review rounds with their fixtures kept verbatim, every design decision on a machine-checked register, and a failures ledger. Try to break it with synthetic test cases (no real names, no real situations) and file it as an issue.

## 6. Projects, SecondSignal, the project's description

A safety layer for AI companions that screens every message for crisis signals before any character answers, with 4,208 tests, 693 evaluation cases, outside review rounds across ten AI model families, and every gap and disagreement on the public record.
