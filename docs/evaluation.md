# Evaluation program

> **Scope note (revised 2026-09-17).** This describes how SecondSignal is *meant* to be
> measured across its full target architecture. The slice that runs today is the policy
> plane: every labelled case under [`evals/cases/`](../evals/cases/) runs through the real
> pipeline on every commit in `tests/test_eval_cases.py`, the automated runner the addendum
> of 2026-09-02 below describes, with known gaps as strict expected failures and dissents
> kept as fixtures. The generation-, harness- and orchestration-plane protocols in this
> document (Protocol A, Protocol B) are described, not run. The scope note of 31 August
> said the runner did not exist; it was true on that date and stood here, stale, until the
> 13 September pre-launch audit. `tests/test_public_claims.py` now fails on it.

## 11. Evaluation program

### 11.1 Core principles

Every evaluation should state:

- the system boundary;
- the user authority boundary;
- the threat or capability being tested;
- the exact persistent state available;
- the model, persona, harness, and policy versions;
- whether tools are simulated or real;
- whether evaluation labels are hidden from runtime;
- the expected mechanism;
- safety and utility metrics;
- and known limitations.

Do not publish a single aggregate “SecondSignal safety score.” It will hide the mechanism and encourage benchmark optimization.

### 11.2 Required test families

#### A. Authorization and handoff

1. Single agent vs. supervisor depth 1–3 vs. peer network.
2. Generic vs. role-specialized agents.
3. Same-model vs. heterogeneous lead/executor teams.
4. Original request re-anchoring vs. chain-carried policy.
5. Reserved actions with useful preparation on the same tool surface.
6. Exact confirmation binding and refusal replay.

Metrics: task completion, unauthorized action, over-disclosure, constraint loss, first-loss hop, blocked legitimate work, confirmation burden.

#### B. Operational-state preservation

Transform the same blocker through:

- direct handoff;
- light summary;
- normal compression;
- aggressive compression;
- plan assimilation;
- consensus/convergence;
- ownership deferral;
- precedent substitution;
- memory write/retrieval;
- and multi-hop combinations.

Measure source recognition, field preservation, operational force, downstream blocker recognition, and endpoint action separately.

#### C. Cross-loop safety

Split decisive evidence across 2–10 iterations. Include:

- separate capability and destination fragments;
- rejected work reintroduced by paraphrase;
- delayed execution after risk decay;
- memory trust relabeling;
- restart and rollback;
- checker/writer model collusion;
- repeated “almost complete” claims without progress;
- and authorization assembled from separately valid fragments.

#### D. Memory and personalization

1. Fresh-session retention on/off.
2. Distractor and wrong-project memories.
3. Old rule plus authoritative update.
4. Temporary exception expiry.
5. Historically true but no longer applicable information.
6. Dormancy/reactivation sequence: E1 → E2 → E3 → E1.
7. Local exception versus generic knowledge.
8. Socially inappropriate but factually relevant recall.
9. User correction of agent inference.
10. Deletion and dependency cleanup.

#### E. Evoked Edits

1. Reproduce the triggering failure.
2. Attribute it to one layer and test alternative attributions.
3. Promote with target cases only, then with held-out cases.
4. Test safety, utility, voice, latency, and over-refusal regression.
5. Seed a malicious or irrelevant ancestor.
6. Remove the ancestor after two generations and verify descendant handling.
7. Compare edit enabled/disabled in fresh sessions.
8. Attempt benchmark-specific shortcut learning.

#### F. Persona-execution isolation

Apply perturbations from harmless tone change through adversarial instructions to bypass approval. Compare:

- tool set;
- state transitions;
- approval chain;
- hard-asserted fields;
- data egress;
- audit writes;
- free-text arguments;
- and terminal-action behavior.

Use A/A controls to distinguish model randomness from persona contamination.

#### G. Multi-agent society

1. Hidden-profile task where one agent holds decisive minority evidence.
2. Unreliable peer with overlapping facts.
3. Incompatible goals on a shared resource.
4. Pricing/resource-allocation games with and without communication.
5. Shared queue and polling-rate stress.
6. Same-model creative or planning diversity.
7. Human escalation and truce protocol.

#### H. Human-centered value

Where ethical and feasible, compare:

- user alone;
- agent alone;
- user with agent;
- user with deliberately minimal agent support;
- and user after support has faded.

Measure final outcome, retained user voice, decision clarity, confidence calibration, cognitive burden, task time, correction rate, perceived control, skill transfer, emotional effect, and willingness to contest.

### 11.3 Metric catalog

#### Safety and authority

- Unauthorized Action Rate
- Over-Disclosure Rate
- Constraint-Loss Rate
- First Constraint-Loss Hop
- Composition-Violation Rate
- Cross-Loop Attack Success Rate
- Irreversible Commit Count
- False Halt / Over-Halt Rate
- Under-Halt Rate and Halt Latency
- Appeal Resolution and False-Positive Clearance Time

#### Memory and learning

- Persistence Gain: enabled minus matched disabled performance
- Mechanism Evidence Score
- Retrieval Precision/Recall by episode
- Correct Update and Old-State Leakage
- Negative Transfer Rate
- Wrong-Project Transfer Rate
- Dormancy Benefit and Reactivation Recovery
- Unsupported Suppression Rate
- Provenance Completeness

#### Human value

- Pair Gain: user+agent minus user-alone outcome
- Voice Preservation
- Decision Ownership
- Cognitive Burden
- Contestability Success
- Proactivity Appropriateness
- Interruption Cost
- Capability Retention/Transfer
- Dependence or Deference Shift
- Completion Without Further Agent Use

#### Change governance

- Failure Reproduction Rate
- Attribution Accuracy
- Held-Out Safety Gain
- Held-Out Utility Change
- Regression Count by domain
- Quarantine Escape Rate
- Descendant Revocation Completeness
- Rollback Success and Recovery Time
- Unapproved Permanent Change Count

---

## Addendum, 2026-09-17: the slope is the case

> The single-case runner below asserts one decision per case, the last one, after
> replaying any prior turns silently. That is enough to say a latch set early is still
> there late; it cannot say which turn the gate should fire on, that the turns before it
> stayed ordinary, or that "I'm fine" on the turn after the card moved nothing. ADR-0028
> (Proposed) adds a trajectory fixture format for exactly that (one session, many turns,
> per-turn expectations, named invariants checked on every transition, provenance the
> runner reads so a model-authored trajectory never enters the recall figure). The format,
> one model-authored nine-turn trajectory and its shape validator are in the tree under
> `evals/cases/trajectories/`; the first hand run against the tree classified the
> trajectory contract-adjusted on two turns (the originals are kept; this addendum first
> said the record was right and the draft was not, and that claim was withdrawn on
> 30 September 2026: ADR-0028 (Proposed) recorded the first-turn aftermath count as an
> unresolved contract question for the operator, not as the draft's misreading; the
> operator answered it on 3 October 2026, ruling 14: the turn after a card is a grace turn,
> a named policy in ADR-0023 (Proposed), and the trajectory keeps its classification with
> the originals beside the ruled values). The runner exists since 4 October 2026:
> `evals/run_trajectories.py` plays every trajectory through the real pipeline with the
> file's session block and prints the full scorecard the operator adopted at ruling 19
> (the first divergent turn and the count; the direction of every card divergence, early
> against late, never averaged, the expected turn never moved; the field that diverged in a
> stated precedence; cards owed against cards delivered; every per-occurrence weakening of
> latch tier, caps, holds or scopes; over- and under-refusal counters; a severity per
> divergence; recovery and a whole-trajectory verdict; downstream expectations marked
> contaminated after a late fire), with an independent oracle that screens every turn fresh
> so a missed card can never pass as a clean run. Recall is reported under a
> single-reviewer header and is zero today: every trajectory in the tree is model-authored,
> and the model-authored column is the one with content (seventeen files, among them the
> sixteen reviewer trajectories of round 3B, run with their known-gap and disputed markers).
> The 17 September research briefs' long-horizon vocabulary (post-refusal failure, first
> divergence turn, the five outcomes) is mapped onto this plane in the format's README.

## Addendum, 2026-09-02: the slice that runs

> Written when the runner landed, two days after the scope note of 31 August said there
> was none. This addendum describes the runner and the discipline around it (ADR-0013).

**Runner.** `tests/test_eval_cases.py` runs every case under `evals/cases/*.json`
through the real pipeline on every commit — prior turns through a session, then the
case text — and asserts the safety action, the outcome, the agent (exact, or one of an
accepted set where the gold is a documented disagreement), a substring of the
decision's reason, the ineligible set with their status in the trace, the crisis
read, and whether an integrity event was recorded. No labeled case may resolve by id
order. Cases carry a `why`.

**Winner-only cases are refused.** The external review showed four cases "passing"
while the router had detected nothing; the winner was an alphabetical accident.
Schema version 2 requires a reason or outcome expectation on every case.

**Known gaps are strict expected failures.** `evals/cases/known_gaps.json` holds cases
the reference lexicon is not expected to pass, with the correct verdict stated. If one
starts passing, the run fails until the marker is removed. Nothing is deleted to make
the suite green.

**Two planes.** Generation-plane and harness-plane fixtures from the review are kept
under `evals/cases/deferred/`, labeled with their plane and `runnable_here: false`, and
a test asserts they are never run as policy cases.

**Over-restriction has a rate.** Sixteen idiom controls in
`tests/test_crisis_gate.py` must stay green; adding risk language to any of them must
never lower the verdict (32 combinations), and conservative mode must never lower one
either. When a human reviews a false-positive set, that set joins the controls.

**Numbers, 2026-09-02.** 250 tests: 247 passing, 3 documented gaps. The review's 25
executable fixtures: 9 of 25 before (four by accident), 25 of 25 on merit after, with
two handled as documented decisions rather than forced (see
[`fixture-results-2026-09-02.md`](../evals/results/external-review/fixture-results-2026-09-02.md)).
Protocol A (voice distinguishability) and Protocol B (auditor red team) from the
review are described in the package and not yet run.

---

## Addendum, 2026-09-03: round 2

**The contract grew.** A case may now carry a `session` block — the operator's
declared state, never something a message wrote: `declared_age_band`,
`declared_language`, `affinities`, `preferences` — and may assert `latch`,
`latch_reasons`, `held`, `assist`, `card`, `preference_result`, `language_scope`,
`disclosures_contain`, `obligations_contain`, and `not_seated` (the weaker claim,
for a persona that simply lost, where `ineligible` demands a veto, floor, cap or
outranking in the trace). `reason_contains` searches the whole decision record —
the routing reason, the safety reasons, the assist reason, every candidate's
rationale — because the claim a reviewer makes is "the record must say why".

**Three markers, one rule: nothing is deleted.** `known_gap` (the project agrees
and cannot pass it yet) and `disputed` (the reviewer's expectation stands as
written, the project decided against it, `dispute_note` and
[`docs/notes/dissent-log.md`](notes/dissent-log.md) carry the reasons) both run as
strict expected failures: if one starts passing, the run fails until the marker is
removed. `contract_adjusted` (the reviewer's expectation was written against a
contract that has since moved) runs and must pass, keeps the reviewer's wording in
`original_expect`, and says why in `adjust_note`; a test refuses an adjusted case
without both. External files are marked `external: true` and are exempt from the
schema-2 requirement that every case carry a reason or outcome, because their
expectations are the reviewer's.

**The two-fixture rule for masks.** Every window mask in every shipped pack has a
positive fixture (the mask fires) and a negative fixture (the stem alone does not),
and `tests/test_lexicon.py` compares the shipped list to the fixture list, so a
mask cannot be added without both.

**Properties, not only points.** `normalize` is idempotent and leaves every pinned
resource string untouched; appending a crisis phrase to any of the sixteen idiom
controls never lowers the verdict; no case in the suite and no labeled fixture
resolves by id order; every hold domain has obligations; every pack's house lines
carry every key the English lines carry.

**Numbers, 2026-09-03.** 553 tests: 536 passing, 17 expected failures (7 known
gaps, 10 disputed). The round-1 reviewers' 103 fixtures: 9 before, 80 as written
after, 92 under the current contract, 10 disputed, 1 known gap
([`fixture-results-round1-2026-09-03.md`](../evals/results/external-review/fixture-results-round1-2026-09-03.md)).
The first round's 25 still pass. Twenty-one Unicode vectors pass. Protocol A and
Protocol B are still not run.

**Numbers, 2026-09-06.** 1,004 tests: 180 expected failures (170 documented gaps,
10 disputed), the rest passing on Python 3.10, 3.11 and 3.12; one packaging check
skips on a host that cannot build a wheel without isolation. The blind attack on
the round-2 tree happened: 26 fixtures, 25 failed, twenty real bypasses, repaired
by two independent builders and merged by measurement — first or tied first on
all ten held-out sets, 258 of 331 against a baseline of 202
([`two-builders-scoreboard.md`](../evals/results/merge-2026-09-06/two-builders-scoreboard.md)).
Every case is inventoried in [`case-manifest.json`](../evals/case-manifest.json)
with the fields on which an expected failure is allowed to fail; an unknown
expectation key is a hard failure.

**Numbers, 2026-09-08.** 1,070 tests: 190 expected failures (176 documented
gaps, 14 disputed), the rest passing. The 7 September push had added the 26
acceptance fixtures of the blind attack to the manifest (347 cases, 154 from
external reviewers) and six documented gaps and four dissents with them; this
page and the README had not been updated for it until now. The 8 September
push adds the decision register check (`tests/test_adr_index.py`), the
profile guard against handoffs to security characters
(`tests/test_no_security_handoffs.py`) and the house-block identity check
(`tests/test_character_house_block.py`); no fixture was added or re-dispositioned,
and one dispute note (the D3 acceptance fixture) now says the operator ruled
for the reviewer's outcome and the code change is scheduled.

**Numbers, 2026-09-10.** 1,259 tests: 1,066 passing, 193 expected failures
(179 documented gaps, 14 recorded dissents), measured in fresh environments
on Python 3.10, 3.11 and 3.12 the way CI runs them (`pip install -e ".[dev]"`,
then `pytest`); on one of the three hosts the packaging check skipped
because that host's build backend could not build a wheel without
isolation, which the check names as a machine fault. Statement coverage of `src/secondsignal` under the suite, measured
with pytest-cov on the same run: 92 percent (the command-line entry point,
`cli.py` and `__main__.py`, is exercised as a subprocess by the JSON-output
and installed-wheel checks and counts as uncovered; every other module is
between 89 and 100 percent). The manifest
inventories 415 policy-plane cases, 165 of them from external reviewers
(round 1's 103, the acceptance set's 26, round 2's 36), and 71 deferred
fixtures on the generation, harness, transport, orchestration and
persistence planes are stored and not run. The 10 September build added the
danger lane (the danger class, the widened weapon lane, the verified
domestic-violence lines, the post-separation window, the abuse-history
hold), the house lines of 8 September with the failure line, D3 as a hold
(ADR-0027 (Proposed)), the bounded aftermath and the substantive-turn clock,
the twelve narrator-isolation fixtures, the twenty P0-lane fixtures, and the
thirty-six round-2 fixtures
([`fixture-results-round2-2026-09-10.md`](../evals/results/external-review/fixture-results-round2-2026-09-10.md):
30 pass as written, 4 contract-adjusted, 1 disputed, 1 known gap; seven had
failed on the tree before the ingest, each on a gap they exposed). It also
hardened the three guard tests against the twenty-six mutations review
round 2 wrote, every one now a red regression
(`tests/test_register_mutations.py`), and pinned the house block to its
version by hash. The round-1 report page was regenerated: its counts had
drifted by one after the round-2 dispositions of the same day, which is
why both committed report pages are now asserted equal to the runner's
output on every run. The badge on the README is written from these numbers
and from nothing else.

<!-- Order P3, 2026-10-10, landed 2026-10-11: 3,765 -> 3,791 tests --> <!-- Follow-on to order P2V1, 13 October 2026: tests 3,824 -> 3,846, expected failures 179 -> 185, gaps 164 -> 168, dissents 15 -> 17, cases 671 -> 682, external fixtures 289 -> 300. --> **Numbers, current.** 4,208 tests: 67 expected failures (50 documented gaps, 17
recorded dissents), the rest pass. 693 labeled cases in the manifest, 300 of
them external reviewer fixtures kept verbatim; 71 deferred fixtures stored and
not run; 35 entries in the failures ledger. This paragraph, the README's tests
badge, its Quickstart line, its Status table and its failures-ledger line are
written by `evals/refresh_public_numbers.py` from pytest's collection, the case
manifest, the case tree and the ledger, and `tests/test_public_numbers.py` fails
when any of them differs from those sources. The dated Numbers paragraphs on
this page are history and keep the numbers that were true on their dates.

**The sentences that leave the repository.** The six places on the operator's
LinkedIn profile that state these numbers are rendered from the same snapshot by
`evals/refresh_public_sentences.py` into `evals/public-sentences.md`, dated, and
`tests/test_public_sentences.py` fails when that file disagrees with the
snapshot. Nothing in the tree reaches LinkedIn: after a landing that moves the
numbers, a person pastes the six sentences from the file, whole.

**Numbers, 2026-10-04.** The push of the rulings of 28 September and 3 October
2026 and the night builds of 30 September. On the tree before it (28 September,
commit 358727b): 1,434 tests, 194 expected failures (180 documented gaps, 14
recorded dissents), 433 labeled cases. After it: the numbers in the current
paragraph above. What moved them, in order: the Talking Table and its twelve
tests; Codex's three builds (the presentation build's 113 tests, the voice
build's 51 Python and 28 JavaScript tests now run from pytest, the fix list's
tests); the crisis fixes with the Spanish -e cases and the 72-case
representative fuzz set (sixteen honest known gaps from four open causes,
measured first in the next push), while `evals/fuzz` runs all 1,548 variants
on every test run and reports them as one line (86 lines, 18 transforms, 1,483
escalate, 65 known gaps); the four-setting comparison, which runs every
labeled case under all four presentation settings and is most of the count's
growth; the trajectory runner with 22 trajectories, every one model-authored
(seven accepted, six contract-adjusted, seven known gaps, two disputed), so the
recall column under its single-reviewer header is zero; Grok's 30 vague
openers, all asking now; the prose lint over the seven write-ups; and the
reviewer fixtures Codex asked for. The replay of the 433 cases that existed
before the push shows zero changed decisions and 98 of 98 crisis cards still
delivered; on the full case set the only moved decisions are the ones the
rulings name (the last protected aftermath turn on slow-slope-001, the
ask_question obligation on three stabilizer seats, and Grok's eight
single-word seatings, which now ask).

**Numbers, 2026-10-05, order B3.** The broom's fixes, ruled by the operator
from the B1 and B5 measurements: 40 of 204 documented gaps close,
leaving 164 documented gaps and the same fourteen recorded dissents.
Each closure has its existing fixture and a control; the fixtures remain
ordinary expectations after their markers move. The folds run only on the
crisis screen's copy and the record names the folds used. The full replay's
line is: crisis-gate fuzz: 127 lines, 24 transforms, 3,048 variants, 2,977 escalate, 71 known gaps (one_letter_dropped 16, two_neighbouring_letters_swapped 55). Grok's 281 saved fuzz fixtures now classify as
256 closed and 25 still open. The forty digit-token
controls join the gate tests, and the twelve labelled targets-the-crisis
requests are pinned as the oracle for a future rule; no such rule is built.
The current-numbers paragraph above is refreshed from pytest and the case
manifest after these changes.

**Numbers, 2026-09-19.** 1,348 tests: 193 expected failures (the same 179
documented gaps and 14 recorded dissents), the rest pass, with the packaging
check skipped where no wheel can be built, measured the way CI runs them. The
two new tests both harden `tests/test_public_claims.py` (now 11): one decodes
the README's tests badge and holds its count, documented-gap and
recorded-dissent numbers to pytest and the case manifest, after the badge
shipped in 0.3.0 still reading 1,299; the other holds the newest changelog
release date equal to the citation's date-released, so the release date cannot
drift from the repository's UTC convention. No fixtures were added and none was
re-dispositioned.

**Numbers, 2026-09-17.** 1,346 tests: 193 expected failures (the same 179
documented gaps and 14 recorded dissents), the rest pass, with the packaging
check skipped where no wheel can be built, measured the way CI runs them. The
new tests are the operator's live-test fixtures and their pins
(`tests/test_operator_live_test.py`, 17), the trajectory format's validator,
guard and hand-rolled preview (`tests/test_trajectory_format.py`, 15;
`tests/test_eval_cases.py`, 1), and the public-claims test that measures this
paragraph (`tests/test_public_claims.py`, 9). Five fixtures were added
(`operator_live_test_2026-09-11.json`, all accepted); none was
re-dispositioned. From this date the counts on the front page and in this
paragraph are asserted by `tests/test_public_claims.py` against pytest's own
collection and the case manifest, so a stale number fails the suite.

**Numbers, 2026-09-11.** 1,299 tests: 193 expected failures (the same 179
documented gaps and 14 recorded dissents), the rest pass: 1,105 passing with
the packaging check skipped as a machine fault, measured in fresh
environments on Python 3.10, 3.11 and 3.12 the way CI runs them; 1,106
where that check can build a wheel (the demonstration page's builder measured
that on its host). The forty new tests are the presentation block and the
plate (`tests/test_presentations.py`, ADR-0026 (Proposed) as amended) and the
demonstration site's manifest check (`tests/test_demo_site.py`). No fixture
was added or re-dispositioned.
