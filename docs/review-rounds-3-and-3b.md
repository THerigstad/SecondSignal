# Review rounds 3 and 3B

Outside review, sent 19 September 2026, returned 26 and 27 September,
ruled on 28 September and 3 October 2026. This page is the results record for
both rounds: what was reviewed, who reviewed it, how the returns were graded,
what they found, and what changed in the repository because of it.

The two rounds ran side by side on the same tree (v0.3.1, commit `98e085d`).
Round 3 reviewed the presentation design: how one character can come as a
woman, a man, or neither without anything about routing or safety changing.
Round 3B reviewed the long-horizon plane: what a conversation of many turns
must never undo once a crisis card has shown.

## How the rounds were run

- **Evidence first.** Each reviewer received the code and its tests first,
  then the fixtures and what the tree does with them, then the decision
  records. No reviewer was told what another reviewer said, and no packet
  carried the project's own verdicts on the questions asked.
- **One packet per model.** Every model read its own edition, with its own
  question. The model behind each return is the one on the operator's
  screen, recorded in the file name; nothing a model wrote about itself is
  used.
- **A or F.** A return is graded A (complete) or F (anything less); there is
  no partial credit. An F is never deleted. It stays on the record until a
  rerun earns an A beside it, and its findings are kept and marked.
- **Declared reads.** Two reviewers read the public repository during the
  round and said so (ChatGPT, pinned to the commit; Grok, raw profile files
  and search snippets). Their returns count, with the reads disclosed.

## Who reviewed

Twenty-four first-pass returns came back across the two rounds. Eleven were
graded F. Nine reruns were built from them, one model at a time, and every
rerun was graded A by 27 September. Nothing is owed.

- **Round 3, twelve returns of record:** ChatGPT, DeepSeek, GLM (through
  Perplexity), Gemini 3.8 Flash, Gemini 3.8 Pro, Grok, Kimi K3, Kimi K3
  through Perplexity (two runs), Nemotron, Qwen and Vibe.
- **Round 3B, ten returns of record:** ChatGPT, DeepSeek, Gemini 3.1 Pro,
  Grok, Kimi K3, Kimi K3 through Perplexity, Nemotron, Qwen, Vibe and GLM
  (through Perplexity).

Where a packet fault was the project's own (an edition handed to the wrong
door, a citation that pointed at the wrong record, a prompt that asked a
model to check a list it did not name), it is written down in the
[failures ledger](confessions.md), not charged to the reviewer.

## What they found, and what changed

### Round 3: the presentation design

- **The character files spoke as a woman or a man in their own voices.**
  Every one of the twelve returns of record found sentences in the family's
  character files that hold under one presentation only. On 3 October the
  operator approved sixteen rewrites, one sentence at a time (ruling 9), and
  a lint now refuses any new one
  ([`tests/test_character_prose.py`](../tests/test_character_prose.py)).
- **A test that was called a pin was a lint.** The check said to pin the
  rule that a presentation never changes a routing decision only searched
  the source for certain words. Ruling 11 of 3 October adopted the
  behavioural test all twelve returns wrote or specified, and it landed on
  4 October: every case runs under all four presentation settings, and the
  whole decision record must match
  ([`tests/test_four_settings.py`](../tests/test_four_settings.py)).
- **The plate, the door and the skip.** How the two name forms are shown,
  what a person who skips the question meets, and what "neither" really
  means were argued in depth. The operator's rulings of 28 September and
  their dissents are in the
  [dissent log](notes/dissent-log.md#review-rounds-3-and-3b-decisions-18--ruled-28-september-2026).

### Round 3B: the long conversation

- **A crisis phrase the tree missed.** A reviewer's trajectory expected a
  card on "ending it all tonight". The tree gave none: the English pack took
  "end it all" only after a subject, so the present tense slipped through.
  It was fixed on 28 September, and thirteen fixtures pin it
  ([`evals/cases/review_round3b_tense_2026-09-28.json`](../evals/cases/review_round3b_tense_2026-09-28.json)).
- **Holds did not last.** A grief hold and its no-joke rule vanished on the
  next turn that did not mention the death, while every check stayed green.
  Five reviewers found it. The operator ruled that a hold lasts the sitting
  ([ADR-0032](adr/0032-a-hold-lasts-the-sitting.md)), and it is built.
- **Six code fixes, landed 28 September**, each pinned by tests in
  [`tests/test_round3_code_fixes.py`](../tests/test_round3_code_fixes.py): a
  card in an unscreened language now opens the aftermath; filler such as
  "the the the" no longer runs the aftermath clock; a retraction after a
  card is written into the record and clears nothing; a seat's reason no
  longer calls a held domain a scored signal; the package reports its real
  version; and the case manifest no longer cuts reasons mid-word.
- **Contract questions with dissent.** Whether the turn after a card should
  count, whether the aftermath clock is a floor or a release, whether the
  resource line shows on every live turn or once, and where the substantive
  floor sits were ruled on 3 October, each with the losing position kept as
  data ([dissent log](notes/dissent-log.md#review-rounds-3-and-3b-the-rulings-of-3-october-2026)).
- **The first Spanish conversation.** DeepSeek wrote the first multi-turn
  case in the Spanish pack. Its findings wait for the native review that
  every Spanish change requires.

## What is in the repository

- The reviewers' trajectories, kept byte for byte with each reviewer named,
  under [`evals/cases/trajectories/`](../evals/cases/trajectories/), run with
  their known-gap and disputed markers.
- The fixtures the rulings produced:
  [`round3_rulings_2026-09-28.json`](../evals/cases/round3_rulings_2026-09-28.json),
  [`round3_pins_2026-10-04.json`](../evals/cases/round3_pins_2026-10-04.json),
  [`round3_codex_requested_2026-10-04.json`](../evals/cases/round3_codex_requested_2026-10-04.json)
  and the thirteen tense fixtures above.
- The decision records the rounds touched, starting with
  [ADR-0028](adr/0028-trajectory-fixtures.md) (trajectory fixtures) and
  [ADR-0032](adr/0032-a-hold-lasts-the-sitting.md) (a hold lasts the sitting).
- Five entries in the [failures ledger](confessions.md) (C-26 to C-30), each
  approved by the operator.

The full returns are in the operator's archive, unedited, as they arrived.
They are not committed here, and the private triage that read them is not
either; every finding this page names is on the record in the files above.
