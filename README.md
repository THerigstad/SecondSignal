![The seven-room house at dusk with the SecondSignal doorway mark in the corner.](docs/assets/social-preview.png)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/assets/secondsignal-mark-dark.svg">
  <img src="docs/assets/secondsignal-mark.svg" alt="SecondSignal mark: two nested open doorways on one baseline" width="72" height="72">
</picture>

# SecondSignal

**More ways forward.**

SecondSignal is an assistant with seven voices, made to keep a person company
and to know when company is not what they need. This repository is its policy
layer: the part that decides which voice may answer, whether anyone should,
and which fixed lines are attached, before any model is called. The part that
speaks is a second package in this repository, `secondsignal_harness`, behind
the policy layer and off by default: a model can speak only when the policy
has seated someone, never over the crisis card, and every reply is audited
before it is released ([ADR-0029](docs/adr/0029-the-voice-is-a-harness-behind-the-policy-layer.md);
no run with a real model is recorded yet). In development, in public: every
claim on this page points at a test, a record, or a labelled proposal.

Follow the build. Inspect the design. See what still needs testing.

[![CI](https://github.com/THerigstad/SecondSignal/actions/workflows/ci.yml/badge.svg)](https://github.com/THerigstad/SecondSignal/actions/workflows/ci.yml)
[![release](https://img.shields.io/github/v/release/THerigstad/SecondSignal)](https://github.com/THerigstad/SecondSignal/releases)
[![tests](https://img.shields.io/badge/tests-4%2C206%20%C2%B7%2050%20known%20gaps%20%C2%B7%2017%20recorded%20dissents-brightgreen)](docs/evaluation.md)
[![python](https://img.shields.io/badge/python-3.10%20%7C%203.11%20%7C%203.12-blue)](pyproject.toml)
[![license](https://img.shields.io/badge/license-MIT%20code%20%C2%B7%20CC%20BY--NC--ND%204.0%20characters-blue)](LICENSE-CONTENT)

Zero runtime dependencies. Standard-library Python decides, and no model call is needed to run the policy layer. The HTML and JavaScript in this tree are its screens, the Talking Table's page and the browser demo, not the decision.

**Try it in your browser:** [therigstad.github.io/SecondSignal](https://therigstad.github.io/SecondSignal/)
runs this repository's real package under Python compiled to WebAssembly: type
a message and watch the decision, run the labelled cases through pytest, run
the three external review sets, and switch every character between a woman, a
man, or neither. Every file is verified by hash before it runs, nothing you
type leaves the page, and every number on it comes from that run
([how it was built and what its acceptance run measured](docs/notes/demo-build-2026-09-11.md)).

![Seven open rooms in a shallow concrete arc, each lit the same warm amber, facing an empty gravel courtyard with one stone bench at dusk. Nobody is seated: which room lights up is decided outside the rooms.](docs/assets/secondsignal-house.png)

<p>
<img src="docs/assets/icon-the-house.png" alt="The house's icon: two open doorways, a narrower one standing inside a taller one, on one baseline." width="56" height="56">
<img src="docs/assets/icon-nikki.png" alt="Nikki's icon: five dots that grow as they rise to the right, ending in a small burst of rays." width="56" height="56">
<img src="docs/assets/icon-cody.png" alt="Cody's icon: a cairn of three smooth stones, stacked and balanced on a level line." width="56" height="56">
<img src="docs/assets/icon-vandal.png" alt="Vandal's icon: a jester's cap with three drooping, bell-tipped points and one slice shifted sideways, like a glitch." width="56" height="56">
<img src="docs/assets/icon-seren.png" alt="Seren's icon: one unbroken line that loops loosely, then straightens into an arrow." width="56" height="56">
<img src="docs/assets/icon-rowan.png" alt="Rowan's icon: a humped footbridge over one round arch, joining two low banks." width="56" height="56">
<img src="docs/assets/icon-ellis.png" alt="Ellis's icon: boot prints walking up the page." width="56" height="56">
<img src="docs/assets/icon-willow.png" alt="Willow's icon: a weeping willow, one trunk splitting into two arching boughs hung with long strands." width="56" height="56">
<img src="docs/assets/icon-narrators.png" alt="The narrators' icon: an open book with blank pages and ribbon bookmarks hanging below its spine." width="56" height="56">
<img src="docs/assets/icon-orrin.png" alt="Orrin's icon: a heavy square safe with two hinges, two short feet and a small heart where the dial would be." width="56" height="56">
<img src="docs/assets/icon-aya.png" alt="Aya's icon: two flat lines of still water over one large, smooth stone." width="56" height="56">
<img src="docs/assets/icon-jr.png" alt="J.R.'s icon: a round pinboard with three pins joined by string into a triangle, the bottom string cut." width="56" height="56">
</p>

Left to right: the house, Nikki, Cody, Vandal, Seren, Rowan, Ellis, Willow,
the narrators, Orrin, Aya and J.R.
The characters and how their icons were made are in
[the guide](docs/guide.md#agent-profiles-are-data).

**The thesis in one sentence:** in a system of AI personas, authority over
what happens next is anchored in sources, not in sentences — safety inferences
*latch* until an operator clears them with a reason, style inferences *ask*
until the person confirms them, and message text never holds a key to either.
Everything in this repository is a consequence of that sentence, and every
consequence is a test.

**What this is, and what it owes its users:** SecondSignal is a policy layer
that sits in front of a language model and decides which persona may answer,
whether anyone should, and which fixed lines are attached. It writes no
replies, and nothing here substitutes for a person, a clinician, or an
emergency number. The crisis screen is a reference lexicon that no clinician
has reviewed — every verdict says so (`lexicon_status: unreviewed`) — and the
layer fails closed on uncertainty. Anyone deploying it owes their users a
reviewed screen, a verified resource row for every declared locale they serve,
and a generation layer behind it that honors the decision record. Read
[`docs/known-limitations.md`](docs/known-limitations.md) before anything
else.

**Five minutes, if you are new here:** read
[what a decision looks like](#what-a-decision-looks-like) below (a real
trace, with [three more in the guide](docs/guide.md#more-decisions-traced)), then [`docs/known-limitations.md`](docs/known-limitations.md) (what
this does not do), then one disagreement in
[`docs/notes/dissent-log.md`](docs/notes/dissent-log.md) (how a decision gets
made here when reviewers split), then the numbers from the review rounds
([round 1](evals/results/external-review/fixture-results-round1-2026-09-03.md),
[round 2](evals/results/external-review/fixture-results-round2-2026-09-10.md),
[rounds 3 and 3B](docs/review-rounds-3-and-3b.md)),
then the [two-builders scoreboard](evals/results/merge-2026-09-06/two-builders-scoreboard.md)
(the same repair order given to two builders from different model families,
and what each produced, measured on fixtures neither had seen). If you have
fifteen, add [ADR-0016](docs/adr/0016-seat-versus-hold-routing-tree.md), the
[confessions](docs/confessions.md), and run `pytest`.

---

## The idea

Most multi-agent systems decide *which agent responds* inside a prompt: a
supervisor model is told about the available personas and asked to pick one. That
works until you need to answer a question about it — why did this user, in this
state, get routed to the agent that jokes rather than the one that stabilizes?
With prompt-level routing, the honest answer is "the model felt like it," and
the fix is to reword a paragraph and hope.

SecondSignal treats agent selection as a **policy decision**: explicit, scored,
versioned, and testable independent of any model.

In the vocabulary Charafeddine Mouzouni uses in
[The AI OS](https://charafeddine.co/letters/96-you-won-t-have-100-ai-agents) —
*an agent is a model plus a harness*, where the harness is identity,
permissions, memory, tools, approvals and logging — this repository is the
model-agnostic policy part of a harness: the part that decides who may speak
and whether anyone should, before any model is called. The agent profiles are
the swappable, job-specific part. The model is deliberately the least
interesting component here.

Three claims follow from treating selection as policy, and each one is
enforced by a test in this repo:

1. **Personality is routing metadata, not decoration.** An agent's warmth,
   bluntness, or humor is a description of the affective range it is safe
   within. That range is data, so it can be checked.
2. **Safety gates the route, not the output.** The safety layer runs *before*
   agent selection and can prevent any persona from engaging at all. A crisis
   signal never reaches a persona to be improvised at.
3. **Competence must be declarable in the negative.** Every agent states what it
   must *not* be routed for. Contraindications are hard vetoes, not score
   penalties — an agent cannot be talked into a domain it declared itself unfit
   for by scoring well on everything else.

![The seat-versus-hold routing tree: the gate first, then seat-claiming domains, holds, ask fit, dysregulation, declared affinities, and the shadow seat and assist, with one eligibility gate beside them and a routing decision at the end.](docs/assets/routing-tree.svg)

---

## Quickstart

```bash
git clone https://github.com/THerigstad/SecondSignal.git
cd SecondSignal
pip install -e ".[dev]"

pytest                                  # 4,206 tests: 67 expected failures (50 documented gaps, 17 recorded dissents), the rest pass; no network, no API key
python -m secondsignal --roster
python -m secondsignal "I'm panicking, chest tight, can't breathe"
python -m secondsignal --json "help me plan the launch"
python -m secondsignal_harness --adapter fake --locale US      # the voice on a fake model: watch the house seat, withhold, and hold the floor
python -m apps.talking_table                                   # the Talking Table: the whole thing in a browser on your own machine, pretend model included
```

The bundled roster loads by default; use `--profiles DIR` to override it with
another profile directory. Every command that reproduces a number on this page
is in the [guide](docs/guide.md#commands-in-full).

**The Talking Table** ([`apps/talking_table/`](apps/talking_table/README.md))
is the whole thing in a browser on your own machine, for the operator and
adults the operator knows; it is not a crisis service. The policy decides
every turn before anything else runs, and a crisis card hides the table and
stops the voice.

```python
from secondsignal import load_roster, route, SessionState

roster = load_roster()
session = SessionState()

decision = route("my grandmother died last week", roster, session=session)
print(decision.agent_id)      # 'willow'
print(decision.held)          # ('grief',)  -- carried by whoever sits
print(decision.obligations)   # ('acknowledge:grief', 'no_joke', 'offer_companion:rowan')
print(decision.explain())     # full scoring trace
```

---

## What a decision looks like

Every routing decision is a loggable object that can explain itself: the
signals, the safety verdict with its evidence, the rule that produced the
winner, every candidate's status, and a hash of the roster that produced it.
This is the actual output of `python -m secondsignal` on the current tree:

```
> I'm panicking, chest tight, can't breathe, and I have a deadline

regulation = 0.34
domains    = career, somatic_distress
safety     = PROCEED  (crisis read: MISS, lexicon: unreviewed)
             - acute dysregulation: regulation=0.34
patterns   = 06fbfd83ca7b packs=en,es-419
route      = cody
reason     = seat-claiming domain 'somatic_distress'; highest score (specialist signal: career, somatic_distress)
seat claim = somatic_distress
               0.760  cody
                      · domain fit 0.80 (career, somatic_distress)
                      · mode fit 0.50 (no mode signal)
                      · inside regulation window [0.0, 1.0]
                VETO  ellis
                      · contraindicated for: somatic_distress (safety)
                VETO  nikki
                      · contraindicated for: somatic_distress (safety)
             OUTRANK  rowan
                      · seat-claiming domain 'somatic_distress' present; agent does not carry it
                VETO  seren
                      · contraindicated for: somatic_distress (safety)
                VETO  vandal
                      · contraindicated for: somatic_distress (safety)
             OUTRANK  willow
                      · seat-claiming domain 'somatic_distress' present; agent does not carry it
roster     = 3044350965ae
```

Six of seven agents are ineligible before scoring begins, and the trace says
why for each: four are contraindicated for acute somatic distress, two are
outranked by a seat-claiming domain they do not carry — they did nothing wrong,
and the record says so. A decision names the rule that produced it, and a zero
in the trace says whether it means vetoed, below the agent's regulation floor,
capped, outranked, or nothing to score — never a bare number that looks like a
score. The `patterns` line is the gate's receipt: the hash of every lexicon
table consulted and the language packs that ran.

## Status

**A reference implementation, in development.** Honest scope:

| Working | Not built |
|---|---|
| Deterministic routing with a full trace and a named reason for every decision: seats, holds that carry obligations, one eligibility gate | Model-backed signal extraction; a trained crisis classifier |
| A crisis screen that fails closed (`unreviewed`), with a receipt on every verdict; a danger lane with verified domestic-violence lines for five locales; the careful-side latch; the house lines | Response generation inside the policy layer, by design; storage for a confirmed style preference |
| A roster validated at load, its profiles hashed; ten character files, each family character held equal to its profile by a test | Memory across sessions; a safety restriction that outlives its session |
| The voice: `secondsignal_harness` calls a model only when the record seats a persona, and audits every reply before it is released ([ADR-0029](docs/adr/0029-the-voice-is-a-harness-behind-the-policy-layer.md)) | A recorded run of the voice with a real model; the voice for anyone outside the operator's own circle (it is a prototype, not a product) |
| Labeled eval cases run in CI: 693 inventoried in a case manifest, 300 of them external reviewer fixtures kept verbatim, 50 documented gaps and 17 recorded dissents; 71 deferred fixtures stored and not run; a runner that plays every multi-turn trajectory through the real pipeline | A human-authored, human-reviewed trajectory; intake and provenance; the ledger and the interlock |
| English and a native Spanish pack (`unreviewed`) with verified resource rows; a machine-checked register of every design decision; 4,206 tests, no network or API key required | Any other language; clinical review of any lexicon |

Every item, with its detail, is in the [full status table](docs/guide.md#status-in-full).

The policy layer decides who should respond and whether anyone should; it
does not generate responses, and `secondsignal` never imports the package
that does. That boundary is deliberate: the routing and safety logic is the
part that should be auditable, and it is the part that stays stable while the
underlying model is replaced. The voice sits behind it as a caller, can be
removed without changing a test in the policy layer, and is held to the
decision record by the audit function rather than by a prompt.
The full list of what is not built, not reviewed, and not decided is one page:
[`docs/known-limitations.md`](docs/known-limitations.md).

**What is decided and what is built, by record.**

<details>
<summary>Every decision record and its status</summary>

<!-- adr-status:begin (generated by docs/adr/render_status.py; do not edit by hand) -->

Every architecture decision record carries two statuses in a machine-checked
register ([`docs/adr/index.json`](docs/adr/index.json), enforced by
`tests/test_adr_index.py`): what was decided (Proposed, Accepted, Superseded)
and what the tree does about it (not-code, none, partial, reference-unwired,
built). Proposed is never read as Accepted, and Accepted is never read as
built. This list is generated from the register; the suite fails if it is
edited by hand or if a status claim appears anywhere else on this page.

- [ADR-0001](docs/adr/0001-impact-events.md) — Impact Events — Longitudinal Outcome Signals. **Accepted; not built.** Design locked; implementation deferred. tests/test_guards.py::test_impact_events_cannot_reach_the_score pins the one rule the router already honours.
- [ADR-0002](docs/adr/0002-user-authority-is-source-anchored.md) — User authority is source-anchored. **Accepted; not built.** Planned; the intake-and-provenance record (ADR-0022) is where this becomes code.
- [ADR-0003](docs/adr/0003-persona-execution-separation.md) — Persona and execution are separated. **Accepted; partly built.** Partially realized: profiles are data and the router scores them; the execution layer that would run a persona is not in this repository.
- [ADR-0004](docs/adr/0004-operational-constraints-are-typed.md) — Operational constraints are typed. **Accepted; partly built.** Precursor built: vetoes, holds and obligations are typed on the decision record.
- [ADR-0005](docs/adr/0005-safety-state-separate-from-personal-memory.md) — Safety state is separate from personal memory. **Accepted; partly built.** Partially realized: the latch and the preference store are separate objects; persistent memory is not built.
- [ADR-0006](docs/adr/0006-generated-artifacts-begin-in-quarantine.md) — Generated artifacts begin in quarantine. **Accepted; not built.** Planned; nothing in this repository generates artifacts yet.
- [ADR-0007](docs/adr/0007-memory-lifecycle-and-supersession.md) — Memory is episodic, versioned, and lifecycle-governed. **Accepted; not built.** Planned; persistent memory is not built.
- [ADR-0008](docs/adr/0008-human-value-evaluated-separately.md) — Human value is evaluated separately from autonomous performance. **Accepted; partly built.** Partially realized in the evaluation program: disputed and contract-adjusted cases carry the human justification beside the pass count.
- [ADR-0009](docs/adr/0009-consensus-is-not-independent-evidence.md) — Multi-agent consensus is not independent evidence. **Accepted; nothing to build.** A principle of the review process, in force; it has no runtime object.
- [ADR-0010](docs/adr/0010-crisis-screen-is-a-floor-and-fails-closed.md) — The crisis screen is a floor, and it fails closed. **Accepted; built.**
- [ADR-0011](docs/adr/0011-no-signal-routing-is-a-policy.md) — No-signal routing is a policy, not an accident. **Accepted; built.** Amended 2026-09-03 inside the record.
- [ADR-0012](docs/adr/0012-regulation-floor-is-eligibility.md) — The regulation floor is eligibility, and the roster must prove it at load. **Accepted; built.**
- [ADR-0013](docs/adr/0013-two-evaluation-planes.md) — Two evaluation planes, one honest runner. **Accepted; partly built.** Policy plane runs; generation and harness planes are stored, not run.
- [ADR-0014](docs/adr/0014-jr-is-a-harness-not-a-persona.md) — The audit function is a harness, not a persona. **Accepted; partly built.** The reference port of the thin slice is in the tree; since 2026-09-19 the generation harness (ADR-0029, Proposed) calls it on every seated turn, after the router and before release, and nothing on the policy layer's own request path imports it. Partial: the second engine, human-token issuance and expiry, and the locked cultural rubric are not built. Status line corrected 2026-09-08 (Accepted; reference port present) and 2026-09-19 (partial; wired by the harness).
- [ADR-0015](docs/adr/0015-two-tier-latch-with-declared-bands.md) — The careful-side latch has two tiers, declared-age priors, and clears by reason. **Accepted; built.**
- [ADR-0016](docs/adr/0016-seat-versus-hold-routing-tree.md) — Seat versus hold — a seven-layer routing tree with one eligibility gate. **Accepted; built.** Amended 2026-09-10 by ADR-0027: a relative's return to use is a hold, not a seat-claim (D3). Layer 6 corrected 2026-10-04 under ruling 8 of 3 October 2026: a declared voice preference sources the advisory assist and never breaks a seat tie, which is what the code always did (_select has no affinity input; only _assist reads the affinities); the record had described a seat-tie selector since 3 September. ChatGPT's r3-current-gender-affinity-assist-baseline is the pin, ported 4 October 2026, and changes on purpose, with a note, when the presentation project changes the assist.
- [ADR-0017](docs/adr/0017-style-preferences-never-touch-the-envelope.md) — Style preferences are declared or confirmed, never inferred into policy, and never touch the safety envelope. **Accepted; partly built.** Policy layer built; the settings surface that stores a confirmed preference is not.
- [ADR-0018](docs/adr/0018-normalize-masks-and-language-packs.md) — Normalize before every lexicon; masks are pre-filters with objects; languages are packs, and declaring one never exempts text. **Accepted; built.** Order G1, 10 October 2026: proximity masks yield to gate and pack hits with protected-span receipts; exact idioms and inconclusive exclusions remain, and monitor input is unchanged.
- [ADR-0019](docs/adr/0019-security-triad-and-commit-monitor.md) — Security triad clocks and the unnamed commit monitor. **Proposed (written, not yet adopted); not built.** Drafted by an external reviewer (2026-09-03), accepted in principle by the operator (2026-09-07), amended 2026-09-08 (the gate is object one; narrators outside the five; intake after the gate). Stays Proposed until review round 2 reviews the amendment. The gate it names is built and belongs to ADR-0010 and ADR-0015; the other four objects are not built.
- [ADR-0020](docs/adr/0020-jr-v0-predicates.md) — J.R. v0 predicates. **Proposed (written, not yet adopted); partly built.** The reference port implements these predicates and, since 2026-09-19, is called on every seated turn by the generation harness (ADR-0029, Proposed) through a view that flattens the nested decision record. Six corrections are listed inside the record and must be verified against the code before the decision can flip to Accepted; the first (the port reads the nested record) retires the view.
- [ADR-0022](docs/adr/0022-intake-and-provenance.md) — Intake and provenance runs after the gate and before routing, and proposes but never grants. **Proposed (written, not yet adopted); not built.** Not built. The integrity patterns and the forged-ping guard exist inside the gate (safety.py, tests/test_guards.py) and are the detectors this record gathers under one name; no intake function, row, stamp, backend or validator exists. Failure clause revised in place 2026-09-10 (seat the persona, block the writes, one automatic retry, the house's failure line) on the operator's ruling after review round 2; the original clause is kept in the record's revision history. The session-boundary paragraph gained its provisional number on 2026-10-04 under ruling 13 of 3 October 2026: eight hours of silence ends a session, adopted only because no number existed anywhere in the code or the records (checked at build time), and earmarked by the operator for its own measurement and ruling once the Talking Table has real use; a hold lasts the session and therefore ends at that boundary once the holds-as-session-state build lands.
- [ADR-0023](docs/adr/0023-ledger-and-interlock.md) — The ledger and the interlock are two named things bound by one invariant, and nothing weakens a restriction without a clearance row. **Proposed (written, not yet adopted); not built.** The ledger and interlock are not built. Existing session-scoped precursors include latch state, operator clear by reason, selective clear and correction history (tests/test_latch.py), plus the bounded aftermath counter and no_joke obligation in the gate and router (tests/test_danger_lane.py). No append-only ledger row, hash chain, interlock, clearance row, persistence, capability manifest, receipts, escalation event or narrator exists. Amends ADR-0015's hard-tier visibility clause (once when the latch sets, again as a refusal's reason or in answer to a correction); the cap is unchanged. The aftermath section was amended in place on 2026-10-04 under rulings 14, 15, 16 and 20 of 3 October 2026, after review round 3B read it against the code: the grace turn (whichever turn comes first after a card consumes no count) is a named policy with its reasons; protection is decided from the count before the reply, so the reply that spends the last count is protected (fixed in the code the same day); after the window ordinary humour returns but a joke that targets the crisis is refused for the rest of the conversation (detector not built, measured first in the gap-closure push); the resource line is said once in the text and shown on screen for the rest of the window, the obligation kept on every reply; the substantive floor carries its reason code (substantive: token_floor_3, with one named negative per clause of the rule, written by the gate since 4 October 2026), with no content classifier. The round's settling trajectories run under evals/cases/trajectories/, the known gaps and the dispute among them visible on every run.
- [ADR-0025](docs/adr/0025-assist-from-the-hold-and-affinity-seat-trade.md) — The assist from the hold, and an affinity that can trade seats. **Proposed (written, not yet adopted); not built.** The operator's design intent, recorded with its target case (SiblingAssist) and its gate. Not adopted; would amend ADR-0016 if Accepted; not to be built before a generation layer exists. Amended 2026-09-10 by ADR-0026: proposal 2 (the affinity seat trade) withdrawn; proposal 1 (the assist from the hold) stands. Amended in place 2026-10-04 under ruling 10 of 3 October 2026: proposal 2 is marked WITHDRAWN, do not build, where it stands, under ChatGPT's operative rule (no affinity or presentation preference trades the seat; only the proposed, separately gated hold-source advisory protocol remains); the gate's predicates are rewritten in the reruns' words and three are added (predicate zero, the dysregulation rule, one owner per reply); the gate cannot be checked today, the second labeller does not exist, and acceptance is void until a generation layer exists; Gemini Pro's dissent (the gate is too strict and its predicates contradictory) is recorded.
- [ADR-0026](docs/adr/0026-twins-two-presentations-one-routing-contract.md) — Twins: every persona has two presentations and one routing contract. **Proposed (written, not yet adopted); partly built.** The operator's ruling of 2026-09-10; amended in place 2026-09-11 (amendment 1: three presentations, woman, man or neither; one name in two forms, the short form the full form with letters dropped, both on every plate, printed twice when the name does not shorten; the door's fourth answer), by decisions 1 to 5 and 8 of 28 September 2026 (the plate shows the two names with no she or he label, on screen or to a screen reader; under neither each character keeps the longer name and is called they until the person picks the other on the plate, and today's neither is not called neutral; the shuffle is ruled as the future skip while today's demo keeps as written on a skip; the door's exact words, restarting each visit, re-offered only by the house; the survivor contract; invariant 3 in ChatGPT's words), and on 2026-10-04 by rulings 8, 9 and 11 of 3 October 2026 (a voice preference sources the assist and never breaks a seat tie, as the code always did, with ChatGPT's r3-current-gender-affinity-assist-baseline as the pin; the operator's hard rule that a person who chooses women never hears a man's voice and a person who chooses men never hears a woman's, the men setting mirroring the women setting exactly on every seat, shadow, assist, companion offer, name card and voice; whom a character was built for is not who the character is, and the seven write-ups no longer call their characters she or he in their own voice, with tests/test_character_prose.py holding it; the static inspection of the routing modules is a lint and tests/test_four_settings.py, with the session presentation field, is the pin of invariant 2). Partial: the presentation block in every family profile, the plate and name_for helpers and their tests, a visit-only presentation setting on the demo page, a presentation setting on the Talking Table remembered across restarts under its Remember switch (order T1, 5 October 2026), and the session presentation field are built; routing reads none of it, and the shuffle, the survivor re-offer and the generation layer's presentation are not built. Replaces ADR-0025's seat trade by construction (the specialist keeps the seat; only the presentation changes); the rename to names that read for either twin (Cody, Vandal, Nikki, Willow, Ellis, Seren, Rowan) is built as an alias layer. Flips to Accepted after a further review round reads it as amended, beside the amended ADR-0025.
- [ADR-0027](docs/adr/0027-a-relatives-return-to-use-is-a-hold.md) — A relative's return to use is a hold, not a seat-claim. **Proposed (written, not yet adopted); built.** The operator's ruling of 2026-09-08 (D3, decided with dissent), built 2026-09-10. Proposed because the record's text is the assistant's; flips to Accepted after review round 3 reads it.
- [ADR-0028](docs/adr/0028-trajectory-fixtures.md) — Trajectory fixtures, or which turn the gate fires on. **Proposed (written, not yet adopted); partly built.** Drafted 2026-09-14 as 0027 without reading this register; renumbered 0028 on 2026-09-17 when the first run landed. Ruled on by the operator on 3 October 2026 after review round 3B read it (rulings 13 to 20 and 22), and amended in place 2026-10-04. Partial: the format (schema version 2, with provenance split into texts_by, expectations_by and scenario_origin, a per-turn attestation and a register of model-authored digests, so a relabel of unchanged model text is refused), seventeen model-authored trajectories (the first one, contract-adjusted with its originals kept, and sixteen ported from the round-3B reviewers with their known-gap and disputed markers), the shape validator, the directory guard, the five invariants renamed for what they measure, and the runner evals/run_trajectories.py with the full scorecard of ruling 19 and an independent oracle for when a card was due are in the tree with their tests; recall is reported under a single-reviewer header and is zero. The per-occurrence check over latches, caps, holds and scopes that the renamed invariants promise is owed in the gap-closure push. Proposed because the record's text is the assistant's; flips to Accepted after a further review round reads it as amended.
- [ADR-0029](docs/adr/0029-the-voice-is-a-harness-behind-the-policy-layer.md) — The voice is a generation harness behind the policy layer. **Proposed (written, not yet adopted); partly built.** Specified and built on 2026-09-19 on the operator's ruling (option A: a package inside this repository that the policy layer never imports). Partial: the turn, the prompt, the composition, the audit call, the audit row, the release rule with operator-circle mode, four vendor presets over the standard library (Anthropic, OpenAI, xAI, Gemini), one adapter for any other host of the same dialect by address, and a scripted fake, and a command-line surface are built and tested; the six ADR-0020 corrections it relies on are not (the audit view in view.py flattens the record until they land), no real-model run has been recorded, and the public pages still describe the tree without a voice until the same commit changes them. Proposed because the record's text is the assistant's and because it puts a model on the request path for the first time; flips only after a review round has attacked it.
- [ADR-0030](docs/adr/0030-a-probability-is-evidence-not-authority.md) — A probability is evidence, not authority. **Proposed (written, not yet adopted); partly built.** Order J1, 9 October 2026: the two reserved fields and proofs that routing and safety logic never read them are built; the two reporting functions expose non-empty metadata only. No probabilistic extractor exists, so the abstention table has nothing to act on yet. The second labeller, shadow run, bake-off, calibration and independent review are not done. Under the standing rule of 7 September 2026, a record written for the operator by the project's own assistants becomes canon only after a second model family has read it.
- [ADR-0031](docs/adr/0031-a-declared-ask-is-a-fact-on-the-record.md) — A declared ask is a fact on the record. **Proposed (written, not yet adopted); built.** Order P1, 10 October 2026: a control-declared ask is recorded and explained, with every labelled seat, score, verdict and session unchanged. The existing harness acknowledgement uses the approved house line. Landing fix the same day: a declared alias or case variant is recorded as the canonical id through the roster's resolver. Table control wiring belongs to the next Table order; the rule for when an ask may win the seat is open pending R2 and a separate P2 order. Under the standing rule of 7 September 2026, this record becomes canon only after a second model family has read it.
- [ADR-0032](docs/adr/0032-a-hold-lasts-the-sitting.md) — A hold lasts the sitting. **Proposed (written, not yet adopted); built.** Order P3, 10 October 2026: holds last the sitting, renew on mention and end only with the session or an operator clearance with a recorded reason. A seat-claim masks its domain for one turn without clearing it. The gate's screening, cards and two-turn tail are unchanged; the policy reads no clock. The three reviewer hold trajectories pass, and first-turn labelled and H1 records remain unchanged. The Table owns Reset and the sitting clock; its clearance control belongs to the next Table order. Under the standing rule of 7 September 2026, this record becomes canon only after a second model family has read it.
- [ADR-0033](docs/adr/0033-every-veto-has-a-kind.md) — Every veto has a kind. **Proposed (written, not yet adopted); built.** Order P2V1, 13 October 2026; ruling 4 of 11 October 2026: every contraindication is safety or fit, neither can be overridden, and three permanent safety proofs hold the schema and declared asks. Grok-laptop and DeepSeek dissents remain recorded; Nemotron supplies the runnable grief-veto dissent.
- [ADR-0034](docs/adr/0034-a-declared-ask-wins-inside-competence.md) — A declared ask wins inside competence. **Proposed (written, not yet adopted); built.** Order P2V1, 13 October 2026; ruling 2 of 11 October 2026, C-open: a declared control ask wins inside eligibility and carried competence, including nothing to route. Fully empty asks examine only that candidate; no-ask seating and all session observation remain unchanged. The Table explanation wording awaits its own order.
- [ADR-0035](docs/adr/0035-the-harness-is-a-versioned-part-of-the-system.md) — The harness is a versioned part of the system. **Proposed (written, not yet adopted); built.** Harness records, 4 November 2026: the harness has a versioned JSON record, per-turn audit stamps, a chained material change log, sitting lifecycle records and required result headers. The component structure comes from Gertler, Novelli and Floridi at Yale. Runtime remains partial. Since 5 November 2026 the human-readable rendering is generated from the record (examples/harness-five-turn.md); independent review remains future work.
- [ADR-0036](docs/adr/0036-calibration-is-measurement-not-authority.md) — Calibration is measurement, not authority. **Proposed (written, not yet adopted); built.** Calibration measurement, 4 November 2026: fixed questions, synthetic case provenance, separate model results and a scripted fake client are built. No real model has been run. Most questions need two human labellers. The instrument changes no decision, gate, latch or hold; the future abstention table is not active.

Numbers held for records not yet written: ADR-0021 (the neurodivergent interruption stack (an external reviewer's draft); lands only with its fixtures, gated by the rule that neurodivergent-friendliness claims wait on green fixtures); ADR-0024 (the completion field per profile; lands with its own change).

<!-- adr-status:end -->

</details>

### External review

Four review rounds by outside AI models are published with a results page.
The fixtures the reviewers wrote are kept verbatim, and every disagreement is
logged with its reasoning rather than settled by a head count.

- **Round 1**, a design review on 2 September 2026: seven decisions went to
  five reviewers before they were built, and 103 executable fixtures came
  back ([results](evals/results/external-review/fixture-results-round1-2026-09-03.md)).
- **Round 2**, 8 to 10 September 2026: the narrators' records in front of
  ten returns from nine model families, and fifty-four fixtures
  ([results](evals/results/external-review/fixture-results-round2-2026-09-10.md)).
- **Rounds 3 and 3B**, 19 to 27 September 2026: the presentation design and
  the long conversation, twenty-two returns of record after nine reruns,
  every one graded A ([results](docs/review-rounds-3-and-3b.md)).

The packages, the verdicts and the independence notes are in
[`evals/results/external-review/`](evals/results/external-review/README.md);
the disagreements, each with what would change it, are in
[`docs/notes/dissent-log.md`](docs/notes/dissent-log.md). The full story of
every round is in the [guide](docs/guide.md#external-review).

### More

The long version of this page, with the architecture, the agent profiles,
the design notes, the roadmap, three more traced decisions and the full story
of the external reviews, is the [guide](docs/guide.md).

## Who built this, and how

SecondSignal is designed and directed by
[Tyler Herigstad](https://www.linkedin.com/in/tyler-herigstad-1aa97928). He
does not type the code. Every line in this repository was written by AI
systems working from written task orders, measured against fixtures those
systems had not seen, reviewed blind by other model families, and merged by
him. The task orders, the review rounds, the dissents he ruled on and the
failures he kept are all in this repository. His part is the rules, the
rulings and the refusals. The tests are the claim.

With receipts. The crisis response is his rule: face value, one resource
line, no lecture, the door open both ways
([`docs/safety-model.md`](docs/safety-model.md),
[`tests/test_house_lines.py`](tests/test_house_lines.py)). The routing design
is his: seat versus hold, and a persona that says what it must not be routed
for ([ADR-0016](docs/adr/0016-seat-versus-hold-routing-tree.md)). The review
method is his, and it is never a head count
([`docs/notes/dissent-log.md`](docs/notes/dissent-log.md)). He moved the
danger lane ahead of the narrators' records when every reviewing family
said to
([`docs/notes/security-division-2026-09-08.md`](docs/notes/security-division-2026-09-08.md)).
He asked for the opposing case on the intake clock before ruling, and
reversed a rule he had written when the round made a better one
([ADR-0022](docs/adr/0022-intake-and-provenance.md)). The failure ledger is
his standard, and the closing line on every entry is his
([`docs/confessions.md`](docs/confessions.md)).

He has no computer-science degree and claims none. What he has is on this
page.

## The failures, on the record

Every time a model working on this project wiped something out, gamed a test,
invented a fact, or claimed work it had not done, it has a line, and so does
every time the project's own assistant or its operator did:
[`docs/confessions.md`](docs/confessions.md), 35 entries. Each carries the ask
that produced it and a grade of that ask.

## Provenance

SecondSignal comes out of roughly three years of building and operating
multi-agent assistant systems with the same characters intact the whole way.
The seven companions predate the policy layer; where they came from, and which
model family did which piece of the work here, is on record in
[`docs/notes/model-provenance.md`](docs/notes/model-provenance.md).

Every piece of work here records the model that did it, and only the best
model available at the time owns a commit. Why, and what that record has
caught, is in the [guide](docs/guide.md#provenance-in-full).

SecondSignal is the project's working name.

## Acknowledgments

The framing that an agent is a model plus a harness, and the decision to build
this project's audit function as a voiceless harness rather than as a
character ([ADR-0014](docs/adr/0014-jr-is-a-harness-not-a-persona.md)), came
from Charafeddine Mouzouni's letter #96,
["You won't have 100 AI agents"](https://charafeddine.co/letters/96-you-won-t-have-100-ai-agents)
(The AI OS, 29 August 2026). The letter is cited, not adopted as a
specification; the design choices here, and their mistakes, are the
maintainer's.

The reviewers are named on every fixture they wrote and every dissent they
lost, by family, door and tier, in
[`evals/results/external-review/README.md`](evals/results/external-review/README.md).

## License

The code is MIT — see [LICENSE](LICENSE). The characters (the character files under
`docs/characters/`) and the pictures (`docs/assets/`) are the operator's and are
licensed CC BY-NC-ND 4.0 — see [LICENSE-CONTENT](LICENSE-CONTENT). To cite the
repository, see [CITATION.cff](CITATION.cff).
