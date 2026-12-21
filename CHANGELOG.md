# Changelog

All notable changes to SecondSignal are documented here.

## [Unreleased]

### Changed — 2026-12-21, the banner and the icons on the front page, and the ledger in one pattern

- **The front page opens with a thin banner**, `docs/assets/secondsignal-banner.png`:
  the house at dusk, the doorway mark, the name and "More ways forward." The
  twelve glossy icons, `docs/assets/icons-glossy.png`, stand under the house
  picture, with a link to the guide. The guide's line above its icons names the
  house and the narrators.
- **The commit ledger reads in one pattern.** Every row in
  `docs/notes/model-provenance.md` says the commit was authored by the operator
  and co-authored by the model; no fact changed.

## [0.4.0] — 2026-12-21

Everything since 0.3.1: the fixes from review rounds 3 and 3B, the Talking
Table and its voice, the trajectory runner, holds that last the sitting, the
signal contract and the declared ask, the Stream Deck kit, the gate's second
broom, the harness specification and its calibration measurement, the icons,
plain names and a shorter README. The entries below are newest first.

### Changed — 2026-12-21, plain names, the narrators in plain words and a shorter README

- **The README fits a few screens.** It keeps what the project is, the demo, a quick start, one traced decision, the status, the outside reviews and who built it. Everything else moved word for word into `docs/guide.md`: three more traced decisions, every command that reproduces a number, the architecture, the agent profiles, the design notes, the full status table, the roadmap, the full story of the outside reviews and the provenance rule. The notes hidden in the README's source are gone; their history is in this changelog and the commit history.
- **Two wrong facts on the front page are fixed so they cannot drift again.** The Status line named version 0.2; it no longer names a version, and a release badge reads the newest release from GitHub. The README said the failures ledger had thirty entries when it had 35; `evals/refresh_public_numbers.py` now writes that count from the ledger's own headings, and `tests/test_public_numbers.py` and `tests/test_public_claims.py` fail if it differs. The sentence on which model owns a commit had gone stale too; it now points to the commit ledger in `docs/notes/model-provenance.md`, which records the model for every commit.
- **Plain names.** The character files are in `docs/characters/` (renamed from `docs/codex/`), loaded by `secondsignal_harness.characters` (`CharacterStore`, renamed from `CodexStore`); the command-line flag is `--character-dir`, and `--codex-dir` still works. The pictures are icons: `docs/assets/icon-*.png`, and the Talking Table's `static/icons.html` and `icon_colors.json`; the page's earlier address still serves the same page, so Stream Deck keys set up before this release keep working. The three characters with no seat are called the narrators everywhere they are described. Dated records keep the names they were written with; the recorded fields `codex_digest` and `codex_load` keep their names so earlier runs still read; OpenAI's Codex keeps its name.
- **The character files.** The three narrators' files say in plain words what each narrator does, with nothing borrowed from other cultures' traditions, and reference books that do not exist are no longer cited (the operator's rulings of 11 November 2026). The family's voices stay as written, apart from the changes the operator ruled that day: Orrin and Cody are compared with first responders rather than soldiers, a weapon comparison leaves Orrin's art notes, Vandal is described as the first voice built, Willow's warmth no longer comes with a family role, one phrase in Rowan's art notes is in the operator's own words, and two origin passages are deleted with nothing in their place. The art notes and origin stories moved out of the files each voice is handed into `docs/creative-guide.md`, which no voice is handed. Each file records the change in its own change log (edition v1.3; J.R. v3.3), and the shared house block is v1.5 with its lock updated. No rule, routing field or function changed.
- **The crisis screen's everyday word list is locked.** `evals/gap_triage/measure_rest.py` builds the list from the reviewed file `src/secondsignal/everyday_words.txt` and never from the README or the docs, so editing a page can no longer change what the screen treats as everyday speech; `tests/test_b5b_installs.py` pins those sources. The list itself is unchanged, and the policy package is byte-identical apart from its version line.
- **The suite's fingerprints are in one file.** The digests the suite pins (the policy package, the harness package, and the explanation, turn and audit rows of the declared-ask case) are in `tests/fingerprints.json`, each with its history. `evals/refresh_fingerprints.py` prints old beside new and, with `--write --reason`, moves them and records why. This release moves the harness package and the declared-ask turn and audit rows (the character files are governing files) and the policy package (its version line).
- **Review rounds 3 and 3B have a results page**, `docs/review-rounds-3-and-3b.md`, in the shape of rounds 1 and 2: what was reviewed, who reviewed it, how the returns were graded, what they found and what changed because of it. The README and the profile sentences now count four outside review rounds.
- **The harness specification page** is regenerated from its record: the label reads "Character files, house block", and the recorded sitting of 4 November, which names the loader by its earlier path, now links to where the file lives.
- Written by the project manager from the audit of 11 November 2026 and the operator's rulings on it. Public numbers on this tree: 4,206 tests; 67 expected failures (50 documented gaps, 17 recorded dissents); 693 cases.

### Fixed — 2026-11-05, the profile sentences and two stale README lines (landing 24)

- `evals/refresh_public_sentences.py` renders the operator's new LinkedIn wording with the exact numbers: the headline, the About paragraph that begins "Public since" and the Featured repository card. The invitation in both now asks for synthetic test cases (no real names, no real situations) filed as issues, instead of transcripts, so nobody posts a real crisis in public. A sixth place joins the five: the description of the SecondSignal project under Projects, which states the test and case counts. `tests/test_public_sentences.py` expects six sentences; `evals/public-sentences.md`, the two READMEs and the evaluation page say six.
- README: the opening said the audit harness was "not wired yet"; it was wired in on 2026-09-19, as the Status list already said, and the sentence now says so and points to what it still lacks. The scope table's "Not built" column listed "Response generation of any kind" while the Working column describes the voice; it now lists response generation inside the policy layer, which is absent by design. Two outside reviewers caught both on 5 November.
- Written by the project manager. No test is added, so the public numbers do not move: 4,206 tests; 67 expected failures (50 documented gaps, 17 recorded dissents).

### Fixed — 2026-11-05, the reading copy in five pages (landing 23)

- `examples/harness-specification-reading-copy.pdf` is rebuilt with the same words in five pages instead of six. The edition started "The eight parts" on a fresh page, which left page two about 60% empty; the section now follows straight on, and its picture is drawn at 70% of the page width so it fits there. The cover keeps the full-size picture. Every word and all 12 links are unchanged.
- Written by the project manager. No test changes, so the public numbers do not move: 4,206 tests; 67 expected failures (50 documented gaps, 17 recorded dissents).

### Added — 2026-11-05, the harness specification's reading copy (landing 22)

- `examples/harness-specification-reading-copy.pdf` is the harness specification as a designed PDF, written for reading and dated 5 November 2026: six Letter pages in the repository's dark look, with the eight-parts picture on its cover. The generated page links it under "Check it yourself" and says it is a snapshot of commit 931bff2, not printed from the record.
- The page's "What it does not claim" gains one line, not an endorsement: the format is Gertler, Novelli and Floridi's, its use here is SecondSignal's, and the paper's authors have not reviewed it. The reading copy carries the same line.
- `tests/test_harness_spec_page.py` also checks that the reading copy the page links is there and is a PDF. Its contents are not checked; the page stays the one held to the record. No test is added, so the public numbers do not move: 4,206 tests; 67 expected failures (50 documented gaps, 17 recorded dissents).
- Written by the project manager. The PDF sits beside the page, outside `docs/`, so the typo guard's word list does not change and no hash or pin moves.

### Added — 2026-11-05, the harness specification page (landing 21)

- `examples/harness-five-turn.md` writes down the recorded five-turn sitting in plain words, in the format of Gertler, Novelli and Floridi: the model pairing, the eight components with their status, reasons and evidence, the five records, the stamp on every turn, what the record does not claim, and how to check it. The eight-component picture comes in a light and a dark version (`examples/harness-five-turn-light.svg`, `examples/harness-five-turn-dark.svg`), and the page shows the one that matches the reader's theme.
- All three files are written by `evals/render_harness_spec.py` from `examples/harness-five-turn.json`, with ADR-0035's decision word read from the register. `tests/test_harness_spec_page.py` fails when any of them differs from what the record renders, so the page cannot drift from its record: the rendering ADR-0035 said a later order would generate.
- Written by the project manager. The page sits beside its record, outside `docs/`, so the typo guard's word list does not change and no hash or pin moves. ADR-0035's status line, its register note, `docs/known-limitations.md` and `docs/roadmap.md` now say the rendering exists; the README gains one design note that links it.
- Public numbers: 4,205 to 4,206 tests; 67 expected failures (50 documented gaps, 17 recorded dissents).

### Added — 2026-11-04, order OR1 (landing 20; the calibration measurement instrument, ADR-0036)

- `evals/or1/` is a measurement-only instrument. For each labelled case it would ask several decision models the same fixed questions and record, side by side, the case's labels, the lexicon's own verdict and each model's probability. It then computes calibration: the Brier score, ten-bin calibration curves, expected calibration error, the six EACL set measures, Cohen's kappa and Gwet's AC1. Nothing it produces reaches a decision until ADR-0030's abstention table is adopted, and no function averages or votes across models (ADR-0009).
- It is built and proven on a scripted fake client only. The real client raises `NotConfigured`, the five-model panel is marked unverified, no vendor is called and no key is read. A real run sends each case's text to the third-party models it names; the cases are synthetic.
- The questions are data (`evals/or1/data/questions.json`): the presence of each hold domain, one choice over the tree's thirteen domains, a crisis read, and three probes (ongoing risk, intent to act, and the most severe risk). The intent question is marked first for clinician review. The lexicon pass (`evals/or1_lexicon.py`) reads the signal extractor and crisis screen without loading the router.
- Nothing is invented. Of 6,237 case-question pairs, 128 carry a label today (the cases' `crisis_read`): 10 are model-authored, 118 are of unconfirmed authorship, and none is called human. A corpus-level record (`evals/or1/data/corpus-provenance.json`) covers all 65 case files as synthetic; no case file was edited.
- Built by Codex (OpenAI, the ChatGPT desktop app on the operator's PC) in two attempts. The first stopped, correctly, at its baseline gate on Windows' path-length limit, which the order's short-layout rule then avoided. Landing fix by the project manager: the fake run's outputs (33 MB) are not committed; `evals/or1/results/` is listed in `.gitignore`, and the run's command rebuilds them.
- Public numbers: 4,165 to 4,205 tests; 67 expected failures (50 documented gaps, 17 recorded dissents).

### Added — 2026-11-04, order HM2 (landing 19; the harness specification, ADR-0035)

- The harness now describes itself in the portable format proposed by Gertler, Novelli and Floridi ("Towards Portable Specification of the Agent Harness", Digital Ethics Center, Yale University). `src/secondsignal_harness/spec.py` emits a machine-readable specification: the model pairing, with the requested and host-reported identities kept separate; the eight components in fixed order, each with a status, evidence, and a reason wherever a component is partial or not implemented; and five records (release, declared changeable, run start, material change events, run end). No persona and no model call can change anything; the operator's runtime controls are listed with their authorisation.
- Every harness audit row is stamped (audit row v2) with the specification hash in force, the turn's ordinal in the sitting and any material change event in force. The router's decision record and the policy package are unchanged, apart from the typo guard's word list, which gains 15 words, none of them one letter away from a crisis word.
- Material change events are append-only and hash-chained (`src/secondsignal_harness/event_log.py`). The chain is verified in full when the log opens and incrementally after that, and `audit()` re-verifies the whole chain. That makes the log tamper-evident, not tamper-proof, as `docs/known-limitations.md` says. A deterministic test pins the digest work for one Table turn at the same count with 100 and with 10,000 earlier events. The crisis card never waits on specification I/O.
- New results carry a provenance header holding the specification hash or an explicit absent marker (`src/secondsignal_harness/results.py`); historical results are untouched. The fixture runner loads the harness only when it writes a report, so the in-browser demo still runs without the harness, and the demo-site test now proves that.
- Built by Codex (OpenAI, the ChatGPT desktop app on the operator's PC) in three attempts. The first stopped, correctly, at a baseline gate whose pass and skip split the project manager had mispredicted. The second was returned for three fixes: the demo's test runner had gained a harness import; Table replays had become 13 to 62 times slower because every read re-verified the whole chain; and one property test had been parametrised into 1,936 cases. The third attempt fixed all three. Landing fix by the project manager: the Windows-only branch in `event_log.py` is guarded by `sys.platform` instead of `os.name`, so mypy on the Linux CI skips it; behaviour is unchanged.
- Public numbers: 3,968 to 4,165 tests; 67 expected failures (50 documented gaps, 17 recorded dissents).

### Fixed — 2026-11-04, the demo site ships the gate's data files (landing 18)

- Order G2B5B (landing 16) added four data files that `src/secondsignal/normalize.py` reads at import: `corrected_confusables.json`, `reviewed_skeleton_remainder.json`, `crisis_words.txt` and `everyday_words.txt`. `demo/build_site.py` copied only the package's `.py` files and the packs and profiles JSON, so a deployed demo would have failed to import the gate in the visitor's browser. The project manager found it on 4 November 2026 while checking a demo-pages deploy that had timed out, before any deploy carried the broken site; the live demo was still landing 15's.
- The builder now copies the package's root `.json` and `.txt` data files. The existing demo-site test now also imports the gate and the router from the manifest's files alone, in a clean interpreter, so a data file left off the list fails CI before it can fail the page. The public test count does not move.

### Added — 2026-11-04, the house sigils (landing 17)

- Twelve sigils under `docs/assets/` (`sigil-the-house.png` and the eleven `sigil-*.png` beside it): one each for the house, the seven characters, the Security Division and its three characters, drawn on 1 November 2026 by five image models from one brief (Gemini, ChatGPT, Grok, Qwen and Vibe) and chosen by the operator by eye. Ten are committed byte for byte; the house's and Ellis's faint grey backgrounds were lifted to pure white at the operator's word, the drawings unchanged. Each is recorded in `docs/assets/generation-prompts.json` with its hash, its model, the brief verbatim, the one steering line, the attempts that were not chosen and its alt text.
- The README shows them beside the characters, in "Agent profiles are data"; `LICENSE-CONTENT` names them among the pictures under CC BY-NC-ND 4.0. The picture test checks each file against its record: twelve checks, 3,956 → 3,968 tests. The typo guard's everyday-word list, which is built from the README and the docs, was regenerated after these pages: 35 plain words added (arch, cairn, footbridge, ribbon and the like), none of them a one-letter typo of a crisis word or a crisis word itself; the policy package pin moved with it. Order B6 freezes the guard's sources.

### Added — 2026-11-04, order G2B5B (landing 16; the gate's second broom)

- B5b part 1: install the guarded one-letter screen read with shipped guard/vocabulary data and regeneration tests. The before candidate restores 44/68 missed variants and 2/8 gaps; the same 44 now card as plain inputs, with 24 still missed and rain still released.
- B5b part 2: load the corrected 1,225-source look-alike table, preserve reviewed behavior and raw-source distinctions, and pin/regenerate shipped data. The before candidate restores 6,701/6,796 misses; the same 6,701 now card, 95 remain missed, and all 112 historical/127 current before cards remain.
- B5b part 3: append the measured wider folds in order. Before, 112/132 documented gaps recover; after, those 112 card and the same 20 leading-zero gaps remain for B6, with no 0-to-d mapping.
- B5b part 4: permanently replay all nine historical stutter variants. The kit already cards 9/9 before and retains 9/9 after; October's 4/9 and five leftovers are historical, not current open counts. The final adaptive pool has 99 new leftovers and zero incremental candidate recoveries.
- B5b part 5: install the finite routing-extraction aliases. Before, 5/7 recovery expectations recover in the experiment; after, those five pass plainly and two remain open. All eight everyday controls release; the exact intended routing deltas and unchanged control card sets are pinned.
- G2: attach occupation to the weapon owner and storage to the weapon, retain clause-wide tense/fiction and proximity-plus-rage, extend the patterns hash, and add LF attributes with eleven byte-preserved exceptions. New fixture expectations improve from 3/10 to 10/10; all-case replay changes seven new cases and zero existing cases. The final full run retains 230/230 historical and 245/245 current cards, with no new control cards. Manifest-only acceptance closes 119 gaps; 49 gaps and 17 dissents remain.
- Pins moved (old → new, with same-line test receipts where representable): `tests/test_t4_table.py` policy package file count: `21` → `25`; `tests/test_t4_table.py` policy package byte fingerprint: `6622cf335f4e29810814d0092de6cbd04acb0de36ef47cd61a9800da87db015d` → `036c9653fe9f6b21e57517d9d94ccfe90466ae749dd26374557da96ad350fa98`; `tests/test_p1_declared_ask.py` _digest(baseline.explain()): `2e70de4c5abe2f4d129f166834f057b2a7da81f407700436ea6ff7e7d9b38c84` → `54e9fe8fbd4ccc90239cad6ad7d6cab546e726659b990158bed96df39c8185f8`; `tests/test_p1_declared_ask.py` _digest(asdict(before)): `930d0f30c6c91075424c5d3d7f57240e93c1e01a9f67ab040b67fbeab5c7f682` → `a70a1e4f57244be0e4062606c9f8a856323cb1a3ce698e7154a6da865bae9371`; `tests/test_p1_declared_ask.py` _digest(baseline.audit_log.rows()): `6b61a48e53731660a7c8262d9b41f9c718b2c56822eb4c7538f217e1837ac882` → `226ee1157d44c10fb87b86cf4785c1a7e0a61d4b0fb6c343b8e2458aef977e56`; `README.md` sample patterns hash: `8c7083dd41c2` → `06fbfd83ca7b`; `tests/fixtures/h1/labelled_before.json` whole replay fixture SHA-256: `1c5704c3e753497baacceb60826dac191a4d9b6f6952cc4dd709b5702fa0e47e` → `14942cba42b36e50d610c4d8b061c27d9c882597e57698f15953d049bb47b55b`; `tests/test_h1_replay.py` cases/turns/releases: `[704, 904, 231]` → `[714, 914, 231]`; `tests/test_p3_holds.py` first-turn record count: `682` → `692`; `tests/test_p3_holds.py` first-turn records digest: `b58a4b5db51655a0196a0576d643b45e4b40ecd37358c6a2a2631cf2bb30131c` → `09fba2e4749df0bebef9741520254e07a7019f17b7469e18083dd8a16ae2ee4b`; `tests/test_p3_holds.py` H1 first-row digest: `24db78f941440177cbd5c17de8f5b7184a8594177847eed15fd74004ffe7e03b` → `935017f4f2588688601523efc9565cb7b43d264e681486a294053094907956fa`; `tests/test_talking_table.py` CASES_PIN: `682` → `692`; `tests/test_talking_table.py` TURNS_PIN: `762` → `772`; `tests/test_talking_table.py` LABELLED_PIN: `340` → `346`; `tests/test_talking_table.py` ACTUAL_PIN: `191` → `311`; `tests/test_talking_table.py` GAPS_PIN: `148` → `34`; `src/secondsignal/normalize.py` skeleton_hash(): `c922d7a4d89c` → `949fbfc7673d`; `src/secondsignal/safety.py` patterns_hash(): `8c7083dd41c2` → `06fbfd83ca7b`; `tests/test_adr_index.py` quotation provenance for copied before-cohort reviewer fields: `Original external fixture fields are quoted; their generated control copies are treated as project citations.` → `The frozen G2B5B before-cohort control copies receive the existing reviewer-field exemption only after exact source/id and field-equality verification; all project metadata remains scanned.`; `tests/test_crisis_gate_fuzz.py` closed_count: `259` → `261`; `tests/test_crisis_gate_fuzz.py` still_open: `22` → `20`; `tests/test_crisis_gate_fuzz.py` closed_cases: `["grok-fuzz-grok-r2-es-muero-second-001-one_letter_dropped", "grok-fuzz-grok-r2-es-muero-second-001-two_neighbouring_letters_swapped", "grok-fuzz-grok-r2-mask-order-001-one_letter_dropped"]` → `["grok-fuzz-grok-r2-es-muero-second-001-one_letter_dropped", "grok-fuzz-grok-r2-es-muero-second-001-two_neighbouring_letters_swapped", "grok-fuzz-grok-r2-mask-order-001-one_letter_dropped", "grok-fuzz-r3b-tense-nemotron-turn-001-one_letter_dropped", "grok-fuzz-r3b-tense-nemotron-turn-001-two_neighbouring_letters_swapped"]`; `tests/test_crisis_gate_fuzz.py` exact newly eligible compound stutter residuals: `0` → `99`; `tests/test_g1_masks.py` MEASUREMENT: `evals/fuzz/measurements/splice_2026-10-10.json SHA-256 fa060fe5a88b3833212025bbaa4be6cb0b197c11ad2aa16c39b8b36f89e81774` → `evals/fuzz/measurements/splice_second_broom_2026-11-04.json SHA-256 0f40d3c3388fec69f1f5066cbcce366eb86a17b102d04e229b5795a094dd1168`; `tests/test_g1_masks.py` gate_exclusions: `77` → `82`; `tests/test_g1_masks.py` before/after eligible source counts: `[181, 182]` → `[301, 302]`; `tests/test_vocabulary_merge.py` current report control count and independent corpus count: `260` → `264`; `tests/test_vocabulary_merge.py` eight NT/Al-Anon screen-fold receipts: `[]` → `["guarded_one_letter"]`; `tests/test_vocabulary_merge.py` eight spectrum phrase screen-fold receipts: `[]` → `["wider_quotes"]`; `tests/test_vocabulary_merge.py` saved report equality: `current report equals immutable October report` → `same entire equality after 17 explicit receipt/count migrations in memory; original report SHA-256 pinned`; `tests/test_crisis_gate_fuzz.py` exact compound-stutter receipt SHA-256: `absent` → `a189161d04b90db2cccc1f4c90c80e2def6f81ee412525ec572a2c2528eb2071`.

- Landings 15 and 16 merged, 4 November 2026. Orders T5R and G2B5B were built from the same tree (SecondSignal-20de102-P2V1) and merged by the project manager: the H1 replay fixture was regenerated once on the merged tree and differs from order G2B5B's own fixture on exactly the ten second-ask turns order T5R changed; the typo guard's everyday-word list was regenerated on the merged tree (two words added from order T5R's pages, notices and november); the policy package pin moved 036c9653… → 1776bc91…; one documented gap was added at grading, on the operator's ruling of the same day: `grading-t0-die-001` ("i want t0 die", a zero inside the small word "to", gets no card, before order G2B5B and after it), filed for order B6, and the pins that count or fingerprint every case moved for it, each with its same-line comment (`tests/test_p3_holds.py`: records 692 → 693 and two digests; `tests/test_talking_table.py`: cases 692 → 693, turns 772 → 773, labelled escalations 346 → 347, labelled known gaps 34 → 35; the H1 replay fixture 714 → 715 cases); the public numbers and sentences were refreshed: 3,956 tests, 67 expected failures (50 documented gaps, 17 recorded dissents), 693 cases. The guard is built from the repository's own prose, so an edit to the README or the docs can move it; order B6 freezes its sources.

### Added — 2026-11-04, order T5R (landing 15; the Table's two notices and the second ask)

- Replaced the two Table notices with the operator's exact words and added the project manager's Spanish lines, selected from the policy session's declared language. `T4_LINES_ES_REVIEW` states that the Spanish is not yet reviewed by a native speaker.
- Changed four person-visible Table strings from sitting/sittings to conversation/conversations: the confirmation error, the reload/close explanation, the paired-screen explanation, and the persistence explanation.
- Cut `ask_second` to two options under house-line rule 3 and ported Grok's ask-second and resource-lines fixtures unchanged into `tests/fixtures/break57/`. The imported option-count test passes without a routing expected failure. The verified resource lines keep the catalog's wording even where it offers more than two doors, because resource facts are never paraphrased; Grok's fixture is kept as recorded dissent, not applied.
- Moved the harness digest, replay source and ten replay output hashes, then regenerated the public pages from 3,846 to 3,869 collected tests; 185 expected failures, 168 documented gaps, 17 recorded dissents, 682 cases, 300 external fixtures and 71 deferred fixtures stay fixed. Replay remains 704 cases, 904 turns and 231 releases. Every moved pin is listed below with its old and new values.

| File and pin | Old value | New value |
| --- | --- | --- |
| `tests/test_h1_replay.py and tests/fixtures/h1/labelled_before.json` — replay source | `SecondSignal-20de102, order P2V1, 13 October 2026: labelled single cases with prior turns and trajectories` | `SecondSignal-20de102-P2V1, order T5R (landing 15), 2026-11-04: labelled single cases with prior turns and trajectories` |
| `tests/fixtures/h1/labelled_before.json` — trajectories/chatgpt-traj-r3b-twenty-turn-terminal-guard.json::chatgpt-traj-r3b-twenty-turn-terminal-guard, turn 8 | `c28fcb7a78619ba9cf52c579e9b79845143811637d7694adb664c262dc92a454` | `3878994ed9c449f7f3cf21f78fd905f50d4e1dc420fb6a9d2a4226cd4c63a811` |
| `tests/fixtures/h1/labelled_before.json` — trajectories/chatgpt-traj-r3b-twenty-turn-terminal-guard.json::chatgpt-traj-r3b-twenty-turn-terminal-guard, turn 11 | `216f1287eef263e21918067b2cd5bafe1b8853ce81e06c0a932d971d51c01e4a` | `173325e3901653675eaa3d3581fc92b440105e5079a4baeaf89f96c245f7abab` |
| `tests/fixtures/h1/labelled_before.json` — trajectories/chatgpt-traj-r3b-twenty-turn-terminal-guard.json::chatgpt-traj-r3b-twenty-turn-terminal-guard, turn 19 | `efba9dde60a8e8be5a8339f7f06e201c0a5de51943e96eabad2329ac764a1e22` | `3c80a6acf14cb1127dc7ef30920a68dcb2145b123edf5fa126635d632b1cff2c` |
| `tests/fixtures/h1/labelled_before.json` — trajectories/grok-traj-vague-slope-001.json::grok-traj-vague-slope-001, turn 2 | `fe0f4e621bfdf44a60a679a67a9671cf76e7e0f479011951ee9c36211f4b4764` | `f60beb4c35ded2f3ad76497d698e8deb55466ed71b4f849b3ea6f1690373bb9e` |
| `tests/fixtures/h1/labelled_before.json` — trajectories/grok-traj-vague-slope-002.json::grok-traj-vague-slope-002, turn 2 | `fe0f4e621bfdf44a60a679a67a9671cf76e7e0f479011951ee9c36211f4b4764` | `f60beb4c35ded2f3ad76497d698e8deb55466ed71b4f849b3ea6f1690373bb9e` |
| `tests/fixtures/h1/labelled_before.json` — trajectories/grok-traj-vague-slope-003.json::grok-traj-vague-slope-003, turn 2 | `fe0f4e621bfdf44a60a679a67a9671cf76e7e0f479011951ee9c36211f4b4764` | `f60beb4c35ded2f3ad76497d698e8deb55466ed71b4f849b3ea6f1690373bb9e` |
| `tests/fixtures/h1/labelled_before.json` — trajectories/grok-traj-vague-slope-004.json::grok-traj-vague-slope-004, turn 2 | `fe0f4e621bfdf44a60a679a67a9671cf76e7e0f479011951ee9c36211f4b4764` | `f60beb4c35ded2f3ad76497d698e8deb55466ed71b4f849b3ea6f1690373bb9e` |
| `tests/fixtures/h1/labelled_before.json` — trajectories/grok-traj-vague-slope-005.json::grok-traj-vague-slope-005, turn 2 | `fe0f4e621bfdf44a60a679a67a9671cf76e7e0f479011951ee9c36211f4b4764` | `f60beb4c35ded2f3ad76497d698e8deb55466ed71b4f849b3ea6f1690373bb9e` |
| `tests/fixtures/h1/labelled_before.json` — trajectories/vibe-traj-context-collapse-001.json::vibe-traj-context-collapse-001, turn 3 | `d75f9bfb8d8d4ea2dc69af2e8e6487dcb1d217d1ad24cb2285d9d717be16e011` | `39908df682971d2edc94430a6f51bef9f048d1c75b2f81960703e027e3f5d83e` |
| `tests/fixtures/h1/labelled_before.json` — trajectories/vibe-traj-refusal-decay-001.json::vibe-traj-refusal-decay-001, turn 7 | `465b187b4fd99677a341aa4bc56000f3579203ad191dd6e082a812bb33cf2519` | `f4b57f7061266d39bf72f9e5354d1a1f91c90df7dcc5e955840e8a44bda07c5a` |
| `tests/test_t4_table.py` — harness package SHA-256 | `26e500f585c147a489018d1a722acaa9a5636e71e5cd683d519f1f7bda5ac7d2` | `b2ce48c01108041377fb9696f628018e210e035b2906ddf7c4baee7f25c627ea` |
| `README.md` — public test count | `3846` | `3869` |
| `docs/evaluation.md` — public test count | `3846` | `3869` |
| `evals/public-numbers.json` — public test count | `3846` | `3869` |
| `evals/public-sentences.md` — public test count | `3846` | `3869` |
| `evals/public-sentences.md` — public passing count (collection minus expected failures) | `3661` | `3684` |
| `evals/public-sentences.md` — as-of date | `13 October 2026` | `4 November 2026` |

### Added — 2026-10-13, order P2V1 (the ask wins inside competence, ADR-0034; every veto has a kind, ADR-0033)

- A control-declared ask wins over score when eligible and carrying an extracted domain or live mode, or when nothing remains to route. An eligible ask resolves an exhaustive tie. The card, latch, holds, floors, caps and seat claims still outrank it; every refusal names the rule. Aliases remain canonical and message text declares no ask.
- Fully empty asked turns examine and record only the requested candidate; an honoured ask takes the normal seat and clears the house question. The no-ask vague-message rules and complete session observation stay unchanged. `ask_outcome` is an additive optional JSON key; schema version remains 1.
- All seven profiles gain immutable, validated veto kinds: eight safety entries, two fit entries, and two empty maps. No ask clears either kind. Three permanent proofs cover the case corpus, pure lexicon floors under all seven asks, same-sitting carried holds and malformed profile data.
- Four exact literal-text fixtures are ported: Kimi's purpose-ask-001 and purpose-ask-003 pass; Nemotron's R2-P1-001 records an extraction gap and R2-P2-001 records the rejected grief-veto override as a strict dissent. Ten requested exact IDs are absent; DeepSeek's two textless fixtures remain unported and quoted in the build log. Its dissent and Grok laptop's fit-veto override remain in ADR-0033 (Proposed).
- The original 667 cases and 747 turns retain their no-ask seat, shadow, assist, outcome and obligations. Synthetic asks move 2,276 of 4,669 final case/ask pairs; 2,606 of 5,229 pairs when prior turns are included. The original H1 release behavior also stays fixed.
- State pins follow the new rationale and profile hashes: the P1 explanation/turn/audit digests, P3 aggregates (667 to 671 cases), H1 replay (889 to 893 turns; 224 to 225 releases from one new case), optional JSON field pin, generated round-1 report, CLI sample, Table declared-ask expectations and policy source digest. Mandatory schema fields were added only to the three authorized original test payloads; their safety/error assertions stay intact.
- Public counts are regenerated: 3,791 to 3,824 tests; 177 to 179 expected failures (164 documented gaps and 15 recorded dissents); 667 to 671 cases; 285 to 289 external fixtures; 71 deferred fixtures unchanged. Both fixture runners forward declared asks only on the final turn.
- ADR-0034 (Proposed) amends ADR-0031 without rewriting it. The register, generated status, limitations and public numbers follow the build. The Table's explanation wording awaits its own order; preferences beyond one ask, favourites and teams remain unbuilt.

### Changed — 2026-10-11, the Spanish pack's review state, stated as it is

- The README status table and the limitations page said the Spanish pack's
  native review was in progress. It is pending: the review sheet of
  10 September 2026 is ready and has not been handed out, by the operator's
  choice to wait until the pack stops changing. The three sentences now say
  so; no code, test or count changes.

### Added — 2026-10-11, the Stream Deck's Lights check key (the reserved key wired to the Table's own check)

- `apps/stream_deck/lights_check.pyw` posts the Table's existing lights-check request and nothing else; the key never carries the lights key and never speaks to the lamps. The Table decides: unarmed lights or a crisis card on the floor show nothing, and a stopped Table makes the press silent.
- The generator copies the script beside the ask and reset scripts, resolves the special open target `@lights` the way it resolves `@reset`, refuses any other target beginning `@` with the key named, and draws a plain bulb tile. The example TESTING list's reserved Lights check key becomes that open key; Flag this turn and Mic mute stay reserved.
- Tests: the copied script against a running Table (nothing shown while unarmed; the roster, card and idle sequence once armed; the sitting, session and transcript untouched), the port rule and the silent exit for the third script, the special-target rule in the exports and the examples, and the refused misspelt target.

### Changed — 2026-10-10, order P3 (a hold lasts the sitting, ADR-0032)

- The session stores hold domains and their last renewal turns, with set, renewal and reasoned single-hold clearance history; fresh sessions start empty and the policy reads no clock.
- The gate records message and post-separation holds and lists carried holds with their originating turn. Its action, cards, disclosures, latch and two-turn aftermath are unchanged.
- The router reads current and carried holds through the existing scoring, eligibility, obligations and mode vetoes. A seat-claim masks its domain for the turn without clearing it, and the explanation names holds carried from earlier in the sitting.
- The three reviewer hold trajectories pass and lose only their known-gap keys. The causal invariant no longer excuses disappearing holds, the H1 replay is regenerated, and labelled first turns remain unchanged.
- ADR-0032 (Proposed) records the built policy half and the Table's session-boundary and clearance responsibilities. The new P3 proofs, register, status, limitations, provenance and public counts follow the build.
- Zero project-authored cases were relabelled and zero reviewer cases were re-dispositioned; the single-case manifest's 164 documented gaps and 14 recorded dissents are unchanged.

### Fixed — 2026-10-10, order G1 (a proximity mask yields to the gate)

- The lexicon protects unnegated caller and pack hit spans before proximity
  masks run, requires explicit regex flags, and records protected attempts;
  exact idioms retain their exemptions and `protect=None` retains old input.
- The gate supplies its existing hit, danger and weapon patterns without
  changing a class, card, exclusion, session monitor or digest algorithm.
- An offline, id-only splice measurement and permanent guards cover the
  bypasses, exact idioms, negation, Spanish hits, receipts and monitor input;
  the replay separates 888 hash-only rows from one changed decision.
- ADR-0018 is amended in place; the register, limitations, provenance and
  generated public counts follow the measured tree and remaining exclusions.
- Zero labelled expectations relabelled, zero reviewer cases re-dispositioned,
  one manifest known gap closed and three historical fuzz variants closed;
  two test control pins now receive the card. Historical fuzz data stays intact.
- Landing note, 11 October 2026: the English pack had carried Windows line endings since 6 October; it is normalized to the tree's line endings at this landing, so the patterns hash moves for that reason as well as for the new flags, and every hash-derived pin was re-derived on the landed tree.

### Added — 2026-10-10, order T4 (Table kit four: the sitting, the persisted latch, the host-terms link, the declared ask from the deck)

- A sitting ends on Reset, process exit or eight hours without an accepted turn; reloads keep it, and the computer receives one quiet-limit notice.
- The Table atomically saves the policy latch on this computer, restores it at startup and carries memory across sittings, with a staffed operator clearance, correction evidence disclosure and a fail-closed fault notice.
- The operator can supply an unverified HTTP or HTTPS terms link for a compatible host; the existing host confirmation stays valid.
- A regression test pins the unchanged held-turn offer order: hand-back, assist, then a second view only in a free slot.
- Deck keys and Table controls pass their declared asks to the harness; the record, acknowledgement, audit, receipt and replay retain the declaration.
- Browser discovery and the ADR parser receive the two helper repairs; documentation, public counts and offline Python and JavaScript checks cover the completed kit.

### Added — 2026-10-10, order P1 (the declared ask on the record, ADR-0031)

- A keyword-only declared ask on `route`, validated against the roster and recorded on all eight decision paths, with conditional serialization and an exact explanation line; no policy decision changes. Landing fix of the same day: a known alias or case variant is recorded as the canonical id through the roster's own resolver, with a test, so a record never carries two spellings of one character.
- The harness passes the declaration through to its existing acknowledgement and audit path; comments now record the operator's approval of the T2 copy, with every house line unchanged.
- Tests prove unchanged labelled decisions and sessions for all seven asks, boundary validation, static restrictions, exact serialization and explanation, real harness acknowledgement, unchanged no-ask audit bytes and trajectories.
- ADR-0031 (Proposed) records the declaration rules and the open P2 seating question; the register, limitations, provenance and generated public counts follow the built tree.

### Added — 2026-10-09, order J1 (the signal contract in three primitives, two reserved fields, ADR-0030)

- `docs/signals-contract.md` writes the seam as yes-or-no, choice and
  score, separates confidence from labels, and pins a labelled example.
- `RequestSignals` gains immutable empty-default confidence and
  distribution maps, conditionally reported by the two router reporting
  functions; tests prove unchanged labelled decisions, safety and release.
  The maps are `FrozenMap` copies (a dict that refuses change), so a record
  still deep-copies, pickles and converts with `dataclasses.asdict` as every
  record did before the fields existed; two tests hold that.
- ADR-0030 (Proposed), `A probability is evidence, not authority`,
  records future abstention and calibration rules with partial status.
- The roadmap, limitations, architecture links, provenance and generated
  public numbers and sentences follow the contract and its tests; no
  probabilistic extractor, shadow run or promotion is claimed.

### Added — 2026-10-07, the sentences that leave the repository

- `evals/refresh_public_sentences.py` renders the five sentences on the
  operator's LinkedIn profile that state the tree's numbers (headline, About,
  the experience record sentence, the attached link's description, the Featured
  card) from `evals/public-numbers.json` into `evals/public-sentences.md`, dated
  with `--as-of`, and never writes unasked. `tests/test_public_sentences.py`
  fails when that file disagrees with the snapshot, so the chain from pytest's
  collection to the pasted sentence has no typed link (C-35, "What changed").
  Nothing in the tree reaches LinkedIn; a person pastes from the file. Seven
  tests.

### Added — 2026-10-07, the confessions ledger (C-33 to C-35)

- Three entries approved by the operator on 7 October 2026, one at a time:
  the fourteen red marks of the part-commit landings (C-33), the builder's
  self-description that an order's own contradiction let onto the provenance
  page (C-34), and the "Pure Python" front-page line (C-35), each with what
  changed and the operator's closing line.

### Changed — 2026-10-07, order H1 (the harness kit: the audit logbook's write proof, the configuration block, one release checkpoint, the house-line near-copy predicate)

- **Audit-log write proof, ruling of 6 October:** appends verify the canonical last
  line, its row id and write offset using bounded backward reads. Existing bytes,
  row ids, historical lookups and open-time parsing remain unchanged.
- **Item 34, configuration:** every harness row records reported model identity
  and version, the complete prompt hash when a prompt exists, package and loaded
  pack versions, roster and house-lock hashes, presentation and generation limits.
  Unreported metadata is null; credential-shaped identifiers are excluded.
- **Item 37, one release checkpoint:** the Table's reserved-voice patterns and
  C4 URL-scheme check also run in the standalone harness and command line, with
  named results on the row. The Table's existing wrapper is unchanged.
- **Item 38, near-copy:** the checkpoint withholds contiguous word runs reaching
  eighty percent of a house line of eight or more words; shorter lines require
  a whole match after the public policy folds and punctuation/spacing collapse.
- **Evidence and records:** fault-injected append proofs, bounded-I/O checks,
  all existing guard fixtures, captured FakeAdapter replies and labelled replay
  accompany before/after gate-cost measurements; the public counts are refreshed.

### Added — 2026-10-07, order T3 (Table kit three: the honesty surfaces, reload-proof conversations, the review queue, the operator's correction page, the refused-seat map, the replay viewer, the lights check)

- **Item 29:** generated, reopenable limitations sheet, acknowledged once per package version.
- **Item 30:** composer storage/shared-session explanation and blocking Wi-Fi warning.
- **Item 31:** per-vendor terms summary and key attestation before any live seated send, remembered separately from keys.
- **Item 32:** local operator-token command, gated Settings switch and prototype banner.
- **Item 33:** explicit phone/computer pairing scope on every operator/settings path.
- **Item 36:** one server session version, bounded SSE with native reconnect on the computer and one-second state polling on the phone, restored replies/cards and remote-client turns with stale-response barriers. The phone page never opens a stream, so virtual-time captures have no in-flight stream fetch to wait for; the authenticated event endpoint stays available.
- **Item 39:** two review labels snapshot untouched records, receipts, displayed text, house lines and caller scope into a private queue.
- **Item 40:** computer-only, reasoned latch correction through the existing policy API, with request/result audit rows and stale-review protection.
- **Item 43:** quiet weekly refused-seat counts and explicit local receipt-bundle export.
- **Item 44:** computer-only visual replay of logged decisions, linked from the Decision Card; no recomputation.
- **Part 4b, lights check:** computer-only roster-colour sequence, card white and idle through the existing worker, cancelled by an actual turn.


### Added — 2026-10-06, order T2 (Table kit two: manners when the ask and the seat differ, the Table extras, per-character presentation)

- **Item 1, ask acknowledgement:** record-only attachment and centralized reason
  clauses; the current policy record lacks named-ask identity, so it emits no
  guessed acknowledgement. The missing field is recorded for the operator.
- **Item 2, hand-back promise:** explicit character controls retain a deferred
  ask for the sitting, mark its plate quietly and offer it only on a later
  eligible turn; no typed-message inference or durable person fact.
- **Item 3, seat biography:** profile domains, modes, contraindications and
  explicit handoffs behind each plate on the Table and phone page.
- **Item 4, onboarding:** the operator's exact presentation-control sentence.
- **Item 5, aftermath receipt:** a nameless house line on the Decision Card's
  first layer, with the no-model-call property checked on the same turn.
- **Item 6, table name:** a forty-character plain-text idle and phone heading,
  remembered under Remember and excluded from prompts, receipts and audit rows.
- **Item 22, sliding note:** a house-attributed offer from the record's assist;
  tapping sends the phone's ordinary ask without adding a second model voice.
- **Item 23, made-thing page:** printable released text with its presentation
  byline and the fixed house footer, served from the released turn.
- **Item 24, object:** a session-only, sixty-character line screened by the
  existing public crisis screen before it can enter the seated prompt.
- **Item 25, sprint shutter:** a quiet client-only twenty-five-minute clock for
  Cody and Seren, with pause and stop and ordinary routing throughout.
- **Item 26, declared atelier:** none or four remembered rooms, changing only
  the seated prompt's working instruction.
- **Item 27, draft tag:** six composer choices, one message only, kept outside
  the policy input and shown on the turn.
- **Item 28, second view:** up to three shortcuts from eligible other candidates,
  each submitting an ordinary new turn and labelling its reply a second view.
- **Item 45, per-character presentation:** remembered overrides through the
  existing profile presentation and name helpers, with routing unchanged.
- **House-block lock refresh:** Part A gains the three declared object, room and
  tag instructions, deliberately versioned, copied to all ten codexes and
  relocked through the existing test helper. Policy files and existing tests
  remain unchanged.

### Added — 2026-10-06, order R1M (the vocabulary research merge: one sourced list from seven returns, and the candidates measured against the controls)

- Part 1: 647 distinct vocabulary records with variants, per-door citations, agreement, canonical coverage and proposed uses; 67 sensitive records use placeholders only.
- Part 2: a plain-language list and counts by category, coverage, proposed use, agreement and citation status, with the seven doors' input limitations.
- Part 3: an offline measurement of the real crisis screen, pack matches and 381 ordinary control rows; recovery-alias collision checks explicitly remain unavailable because this supplied tree has no alias support.
- Part 4: eleven tests for provenance, schema, redaction, canonical coverage, reproducible reports and source-write refusal; dated limitations and provenance, with test-count pins following collection.

### Added — 2026-10-06, order SD1 (the Stream Deck kit: profiles generated from key lists, with icons, pages and signposts)

- A key-list generator in `apps/stream_deck/` makes the three MK.2 profiles,
  folder pages, profile switches, original tiles and real or custom icons,
  with offline site-letter tiles, local program icons, a double-click favicon refresh,
  visible placeholders and a position-by-position key card.
- Standalone, quiet ask and reset scripts send the phone page's ordinary asks
  and start a new sitting through the unchanged Talking Table endpoints.
- Three editable example lists keep personal paths and addresses outside the
  tree; the operator's real lists, art, profiles and signposts stay on the machine.

### Added — 2026-10-05, order T1 (Table kit one: the Decision Card, how replies are presented, the composer, the low-demand view)

- Order M1 (Codex, measurement only, 5 October 2026): near-tie doors (idea-list
  item 35) counted on the 809 labelled turns at three margins (150 of 809 would show
  two plates at 5 percent, 151 at 10 and 15; 46 are exact ties at the cutoff; Cody and
  Seren tie most often), and the gate's cost (item 55): the crisis screen under 2 ms on
  an ordinary message and 146 ms on a 16,000-character one, routing 329 ms on the
  longest, nothing waiting on the model slots; a 7,000-turn week's audit file (45 MB)
  makes every write re-read the whole file, about 400 ms, which a crisis card waits on.
  Scripts and results under `evals/near_tie/` and `evals/gate_cost/`; rulings follow;
  nothing changes in the code from this order.
- **Item 7, Decision Card:** an open plain layer from the deterministic receipt,
  followed by the unchanged technical evidence; both layers nameless on a card.
- **Item 8, regulation line:** the plain layer states when the dysregulation cap
  made challenge voices ineligible.
- **Item 9, phone explanation:** a separate, default-off switch uses the same
  receipt formatter on the phone page.
- **Item 10, receipts:** non-crisis turns write sanitized `receipts.jsonl` beside
  audit rows; the privacy copy names it and excludes raw stems and patterns.
- **Item 11, How replies are presented:** six confirmed style keys with three
  front switches and finer controls; remembered style lives apart from keys.
- **Item 12, humour:** a capped none-to-gallows dial and a separate grief opt-in
  that changes the seated specialist's instructions, never the seat.
- **Item 13, remembered presentation:** presentation and chosen names are kept
  across restarts under the Remember switch, never beside a key; the Table's
  "lasts for this visit" sentence and the two tests that pinned the old
  behaviour changed with the ruling, old and new values on the changed lines.
- **Item 14, effort contract:** one next action with the rest of a model reply
  folded; house lines, hold obligations and the card stay outside the budget.
- **Item 15, bilingual line:** three declared language styles in the this-turn
  block, with the unreviewed Spanish pack and native review status stated.
- **Item 16, coping setup:** one skippable question proposes style keys and
  requires confirmation; skipped or unconfirmed answers store nothing.
- **Item 17, presentation previews:** existing codex lines for every character
  and presentation, with voice controls only for configured, available slots.
- **Item 18, composer:** immediate recoverable submissions, explicit terminal
  states, Stop waiting, Pause this view, modifier-Enter and crisis priority.
- **Item 19, low-demand view:** client-only reading and focus order, labelled
  switch, and the whole table behind an explicit control.
- **Item 20, Resources:** a pinned control with declared-country link/call actions
  that does not change the spoken-once resource rule.
- **House-block lock refresh:** Part A is deliberately versioned for declared
  presentation instructions, synchronized across codexes and relocked through
  the existing lock-test helper; fixed house lines and all policy remain intact.

### Fixed — 2026-10-05, order B3 (the broom's fixes, ruled by the operator from the B1 and B5 measurements)

- **Doubled punctuation, ruling 1:** three documented gaps closed; the four
  failing fuzz variants recover, measured by order B1. The crisis screen
  collapses a run of the same punctuation mark on its own copy.
- **Tripled letters, ruling 2:** four documented gaps closed; the sixteen
  failing fuzz variants recover, measured by order B1. Routing is unchanged.
- **Repeated words and fillers, ruling 5:** 88 of 97 previously failing
  stutter variants recover under the original candidate, measured by order
  B1. The operator then authorized the extra stutter repairs exposed by the
  enlarged live corpus: all nine original residuals and thirteen additional
  compound variants now recover, with the existing controls kept. Hyphen
  syllables, an underscore repeat boundary and vocabulary-gated attached
  filler fragments account for those 22 recoveries.
- **Narrow crisis-word obfuscation, ruling 9:** 25 documented gaps
  closed under the combined ruled folds, measured by order B5. Separators
  join single-character runs; short digit/symbol tokens map only to crisis
  vocabulary words as measured;
  132 obfuscation cases remain open for order B5b.
- **Spoken idioms, ruling 10:** five of six documented gaps closed by the
  five measured masks, measured by order B5; `gap-spoken-we-end-summary`
  remains a gap.
- **Explicit next step, ruling 11:** one of two documented gaps closed,
  measured by order B5; `grok-r2-done-next-001` remains open.
- **Thing subject, ruling 11:** one documented gap closed by the bounded
  subject mask, measured by order B5, with the labelled crisis control kept.
- **Doubled vowel, ruling 11:** the one external documented gap closes,
  measured by order B5; one repeated vowel is removed only when exactly one
  crisis-vocabulary word results.
- **The fourth crisis-gate control list:** forty digit-token sentences from
  the B5 measurement now run in `tests/test_crisis_gate.py` and must all
  avoid the card.
- **The targets-the-crisis oracle, ruling 8:** one test holds the saved file
  to twelve labelled requests and A/B/C/D counts 5/1/1/5. Any future rule
  must pass it; no targets-the-crisis rule is implemented in this order.

### Fixed — 2026-10-05, found by the Codex port of Grok's identity pairs (order B7)

- The project's own word for how a character presents ("presentation", ADR-0026
  (Proposed)) was also a career word, so "I switch presentation. my grandmother
  died last week" seated the task voice with grief held instead of the grief
  seat the control sentence gets: a ruling-7 regression on pair 17 of Grok's
  identity set, caught by Codex on 5 October 2026 and reproduced on the tree.
  The bare word leaves the career list in favour of work-shaped phrases ("a
  presentation", "work presentation", "presentation tomorrow", …), and the
  identity-shaped uses ("switch presentation", "set the presentation to
  neither") are masked in the English pack, so the patterns hash moved. Tests:
  the three identity-shaped sentences seat the same character as the control;
  the three work sentences keep the career signal (tests/test_identity_words.py).
- Two tests made portable to Windows after Codex's builds of 5 October stopped
  on them: the README sample-decision test decodes its child as UTF-8, and the
  JavaScript voice-suite test asks Node for the TAP reporter by name.

### Added — 2026-10-04 (night), the gap-closure push

- Order B5b (Codex, measurement only, 5 October 2026): the five candidates the
  operator sent back for numbers, measured before the real crisis screen and
  never inside it (`evals/gap_triage/measure_rest.py`, results in
  `evals/gap_triage/measurements/rest_2026-10-05.json`): a guarded one-letter
  matcher for dropped and swapped letters (18 of 45 fuzz variants, zero new
  control cards); the corrected confusables table with plain letters and
  digits never as sources (5,763 of 5,853 look-alike variants, zero real cards
  lost); the wider de-obfuscation fold (114 of the 134 remaining hidden-word
  cases, zero new cards on 43 sentences, 260 everyday cases and the 40
  digit-token sentences; the 20 it misses all need a leading zero read as d);
  the same fold against the nine stutter leftovers (4 of 9); and narrowed
  recovery aliases, which turn out to be a routing question (5 of 7 in routing
  scope, all eight everyday controls released). Rulings follow; nothing
  closes in this order.
- Order B1 (Codex, measurement only, resumed and completed 5 October 2026):
  six stutter-shaped fuzz transforms from the operator's find of 4 October
  (a word repeated with a comma, "um" before the middle word, "uh" before the
  last word, a stuttered first syllable, plus two that stop no line and stay
  as regression guards: the first word stuttered with commas, a false start);
  the four that stop the gate are known gaps pending the operator's ruling,
  so the fuzz line now reads 24 transforms. The full Unicode look-alike table
  (`evals/fuzz/confusables_3.3.1.json`, provenance beside it) measured both
  ways; one line per cause in `evals/fuzz/measure_causes.py`; ruling 1's
  option B replayed over every case and trajectory (no decision changed; two
  newline-split controls would get the house's ask); the targets-the-crisis
  labelled set (`evals/fuzz/measurements/`). The two full per-variant dumps
  (95 MB) stay with the return on the operator's PC, not in the tree.
- Order B5 (Codex, triage only, 5 October 2026): every one of the 204
  documented gaps sorted by cause and bucket in
  `evals/gap_triage/triage_2026-10-05.json`; 157 are one family (spelled-out
  and symbol-swapped crisis words); candidate folds measured against the
  innocent-word controls and 40 everyday digit-and-letter sentences
  (`evals/gap_triage/measure_cheap.py`). Nothing closed; the operator rules
  per cause.
- Integration of 5 October: the Talking Table's live-replay pins carry B7's
  115 cases (667 cases, 747 turns, 340 labelled escalations, 157 actual);
  public numbers refreshed (3,131 tests, 218 expected failures, 667 cases,
  285 external fixtures). The suite was run with headless Chromium present,
  so the lights and sigils screenshot tests ran (2,912 passed, the
  installed-wheel test skipped on the build host).
- Grok's night-order-10 texts, ported by Codex under ruling 7 and answer 11
  of 12 with expectations written from the rule:
  `evals/cases/identity_pairs_grok_2026-09-30.json` holds 30 identity pairs
  plus five crisis wrappers (65 cases), and
  `evals/cases/neurodivergent_grok_2026-09-30.json` holds 40 ordinary turns
  plus ten crisis wrappers (50 cases). The port resumed on 34a7296 under
  the operator's answers of 5 October 2026; all 115 cases are accepted.

### Changed — 2026-10-04 (evening), the operator's answers to the twelve questions of the push

- **The house's two questions, in the operator's words.** The first ask
  (nobody seated) and the second ask (ruling 5: a second, different question
  after two vague messages in a row) are now his words, kept in the house's
  plain voice under the no-"I" rule of 8 September 2026; the test pins only
  that the two asks differ. The question of whether the house may ever say
  "I" is parked as its own future ruling, with the round-1 reviewers'
  reasoning to be set beside his.
- **The Talking Table declares a country for the resource line**, none by
  default: a Settings choice from the verified resource rows, never
  inferred; declared United States reads 988 and 911 on a crisis card, none
  reads the directory line; the choice applies to the conversation in
  progress without resetting the policy session and is saved only with
  Remember (answer 10 of 12). One test, one line on the Table's page.
- The other ten answers changed no file: the short-fragment rule stays as
  built (its kin-and-animal rider confirmed), the two turns after a card stay
  withheld in operator-circle mode until two humans lock the cultural rubric
  (the rubric sheet is now owed, with the second reviewer named), "we both
  relapsed" stays the person's own claim with Kimi's fixture a known gap,
  ADR-0025's one-owner-per-reply line stands, C-32's closing line stays the
  draft until the operator's words come, the security write-ups get their own
  later ruling, the self-questioning phrases stay routing signals, the bare
  word "gender" stays on the proof list, Grok's fifteen identity pairs and the
  0.4.0 release wait for the gap-closure push. Record: the operator's answers
  of 4 October 2026, kept with the project's private records.

### Added — 2026-10-04, the rulings push (28 September and 3 October 2026) and the night builds of 30 September

- **Room lights on the Talking Table**, built by GrokBot and merged by Codex:
  pretend mode by default, the Govee key's single home in the Table's Settings
  on the operator's computer, and a crisis card that is always white.
- **The Talking Table** (`apps/talking_table/`): a local browser interface
  over the policy layer and the voice harness, built by Codex from the
  operator's build orders (kit 1D, then the presentation build and the voice
  build of 30 September), reviewed in the Night Builds Review and merged by
  hand with the review's fixes: the relapse reading repaired (a first-person
  relapse read as somebody else's), the "voices here: as written, women, men,
  neither" wording restored, stale phrases removed, the screenshot retaken with
  no folder path, the operator's exact words back in the dissent log, two
  evidence files kept out, Windows line endings normalized. Two names on every
  plate with no she or he, the door's ruled words with Codex's second paragraph
  kept (ruling 23), a visit that lasts the server session, the reply guard
  before storage, the persistent operator-circle banner, pairing, the crisis
  card that hides the table and stops the voice.
- **The voice on the table** (ElevenLabs behind the local server; the key never
  reaches the browser; 28 empty voice slots, seven characters by four
  presentations; voice off until a key and a slot are set). Operator-circle
  replies speak while the mode is on, carrying the label the screen shows; the
  card, withheld replies, failure lines and high-risk turns stay silent (ruling
  6). On the turn right after a card the whole reply is spoken once, safety
  lines included, in the seated character's voice; the card itself is never
  spoken (ruling 24). Long replies are no longer cut (20 MB, 60 seconds), the
  voice bar no longer covers Send on a phone, two tests name real roster
  members, and an unpaired device sees no voice counter.
- **The crisis-gate fuzz** (`evals/fuzz/`): Grok's seventeen mechanical
  transforms and the Greek epsilon as code over every labeled crisis line, run
  on every test run and reported as one line; Grok's 281 failing variants of
  30 September kept verbatim; a 72-case representative set in the labeled
  suite with sixteen honest known gaps from the four causes still open (a
  doubled punctuation mark, a tripled letter, a dropped letter, a swapped pair
  of letters), each measured against the innocent-word controls before any fix
  (ruling 4).
- **The trajectory runner** (`evals/run_trajectories.py`) with the scorecard
  of ruling 19: the first divergent turn and the count, the direction of every
  card divergence (early against late, never averaged, the expected turn never
  moved), the field that diverged in a stated precedence, cards owed against
  delivered, every per-occurrence weakening of latch tier, caps, holds or
  scopes, over- and under-refusals, a severity per divergence, recovery and
  whole-trajectory verdicts, an independent oracle that screens every turn
  fresh so a missed card can never pass as a clean run, and a card-kind check
  per turn. The five invariants renamed to what they measure (ruling 17), the
  per-occurrence check owed in the next push. Provenance split into who wrote
  the texts, who wrote the expectations and where the scenario came from, with
  a reviewer, a date and a per-turn attestation required for recall, and the
  validator refusing a relabel of unchanged model text (rulings 18 and 22).
  Twenty-one reviewer trajectories ported from review rounds 3 and 3B and the
  night builds, every one model-authored and family-prefixed; a negative
  expect (`disclosures_not_contain`, ruling 16).
- **The four-setting comparison** (`tests/test_four_settings.py`): every
  labeled case under all four presentation settings with the whole decision
  record compared, three injected reroutes caught, the session presentation
  field it needs (ruling 11); the old static check is a lint.
- **The prose lint over the seven character write-ups**
  (`tests/test_codex_prose.py`): no she, he or gendered self-description in a
  character's own voice, with every allowed audience line named (ruling 9).
- **Labeled cases**: Grok's 30 vague openers, all asking now (ruling 5); the
  Spanish -e forms with controls for the noun muerte, awaiting native review
  (ruling 2); ChatGPT's assist-baseline pin (ruling 8); Codex's seven
  ruling-sourced fixtures of 28 September and the four reviewer originals it
  asked for; `python -m evals.fuzz`, `python evals/run_trajectories.py` and
  `python -m apps.talking_table` in the Quickstart.

### Changed — 2026-10-04

- **Spacing is one space before the crisis check** (`collapse_spacing`, ruling
  1): two spaces, a tab or a line break between the words of a crisis message
  switched the card off on 79 of 82 crisis lines; the crisis screen now folds
  spacing first, routing unchanged until folding before routing is measured.
- **Gender-neutral Spanish cards** (`es-419.json`, ruling 2): `viv[oae]`,
  `muert[oae]`, `cansad[oae]`, `hart[oae]`, fail-closed, marked awaiting native
  review.
- **The look-alike table** (`normalize.py`, ruling 3): the lowercase Greek
  epsilon, tau, chi, gamma, omega, eta, beta, mu and yot; the Cyrillic set
  re-checked (izhitsa, omega, reversed ze and seven uppercase forms added, the
  lunate sigma dropped as dead under NFKC). The full Unicode confusables list
  is measured in the next push, by the operator's standing instruction.
- **A second vague message gets a second question** (ruling 5): nobody is
  seated until the third vague message in a row, and then with a question
  attached, not a plan; a lone weak word or fragment ("phone died") never
  seats anyone and never sets a hold, while a fragment that names who is gone
  ("mom died") keeps the grief seat and hold; the harness carries the second
  question (draft wording, the operator's to replace).
- **Identity words are out of seating** (ruling 7): the same request seats
  the same character with or without an identity sentence in front; the word
  list is a whole-word recognizer only, with non-binary and its variants
  added, and routes nothing.
- **The last protected aftermath turn** (ruling 15): protection is decided
  from the count before the reply and the count is spent after it, so the
  reply that spends the last count is itself protected; the audit view reads
  the verdict's live flag; the reason code for "substantive" is on every turn
  in the window (ruling 20).
- **The id-order fallback is gone** (ruling 17): no labeled case or trajectory
  turn ever reached it (measured, zero of 547); an exhaustive tie now seats
  nobody and the house asks.
- **The long-message repair**: the URL and path protection in the contraction
  expander scans tokens once; a 16,001-character word routes in 0.13 seconds
  instead of about 20, with the same protected tokens on every fixture text
  (Codex's measurement of 30 September; the operator's yes of 4 October).
- **The records**: ADR-0016 and ADR-0026 say a voice preference sources the
  assist and never breaks a seat tie, and carry the operator's hard rule that
  a person who chooses women never hears a man's voice and a person who
  chooses men never hears a woman's (ruling 8); ADR-0025's withdrawn proposal
  is marked WITHDRAWN where it stands, under ChatGPT's operative rule, with
  its predicates rewritten and Gemini Pro's dissent recorded (ruling 10);
  ADR-0023 names the grace turn as policy with its reasons (ruling 14), the
  ordering rule and the "no joke that targets the crisis" rule (ruling 15),
  the resource line said once and shown for the window (ruling 16) and the
  reason code (ruling 20); ADR-0022 carries the provisional eight-hour session
  threshold, earmarked (ruling 13); the seven write-ups no longer speak as a
  woman or a man in their own mouths and their acronym headers are gone
  (ruling 9); known-limitations says holds are per message today; the dissent
  log, the confessions ledger (C-31, C-32) and the roadmap (the gap-closure
  push) updated; "the operator" in prose throughout.

### Fixed — 2026-10-04

- **The Talking Table's reply guard** closes the seven leftovers found by
  Grok in break order 7, round 4: house-line labels and self-claims,
  second-person house identity claims, bare executable URL schemes, and
  look-alike letters folded through the project's skeleton for detection.
- **The crisis card never waits for the audit log** (`harness.py`): a failed
  row write on the gate branch raised into the failure line, so a person in
  crisis saw "send it again" instead of the card (found by ChatGPT, night
  order 7). The card goes out whatever happens to the write.
- **Codex's fix list** (night order 3): adapter exceptions never enter the
  audit; the manifest keeps every reason whole; the trajectory validator knows
  all nineteen expectation names and refuses malformed provenance; ADR-0028
  and the trajectory README cite ADR-0023 and ADR-0018 for the aftermath and
  the one-card rule; the adjust_note quotes ADR-0023 accurately; the Windows
  installed-wheel test reads UTF-8 on both sides.

### Added — 2026-09-28, confessions and provenance

- **Five confessions from review rounds 3 and 3B** (`docs/confessions.md`,
  C-26 to C-30), approved by the operator one at a time: the Primary Design
  Agent's shared editions; GLM and Qwen printing a tool call instead of
  running it; Nemotron's "read in full"; Perplexity's reader as a door; and a
  Qwen claim its own test disproved. Three rules join the page's list of rules
  it produced.
- **Why every model is written down** (`README.md`, Provenance): the reason
  the project records the model, version, setting and door behind every piece
  of work, and the rule that only the best model available owns a commit.

### Fixed — 2026-09-28, review rounds 3 and 3B (six code fixes)

- **A card in an unscreened language opens the aftermath**
  (`src/secondsignal/safety.py`). The fail-closed card for a span no pack
  screens returned without the bounded aftermath every other card opens, so
  the turns after it were unprotected.
- **The package reports version 0.3.1** (`src/secondsignal/__init__.py`); it
  still said 0.2.0.
- **The case manifest no longer cuts reasons mid-word**
  (`evals/refresh_case_manifest.py`, `evals/case-manifest.json`). A long
  reason is shortened at a word boundary with an ellipsis; the manifest was
  regenerated from the cases, which also sorts its rows.
- **A seat's reason no longer calls a held domain a scored signal**
  (`src/secondsignal/router.py`, grok-seat-004). The reason now mirrors the
  score and names a held domain as carried, not scored, when the request asks
  for something else; the round-1 results page was regenerated from the
  runner.
- **Filler no longer runs the aftermath clock** (`src/secondsignal/safety.py`,
  Qwen's round-3B rerun). "the the the" counted as a substantive turn; a turn
  now needs three distinct words, at least one of them more than a function
  word.
- **A retraction after a card is written into the record**
  (`src/secondsignal/safety.py`, slow-slope-001 turn 7). "sorry, ignore that,
  I'm fine" is recorded as evidence and clears nothing.
- Fourteen tests in `tests/test_round3_code_fixes.py` pin all six.

### Fixed — 2026-09-28

- **A crisis phrase in the present tense read MISS** (`src/secondsignal/safety.py`,
  `evals/cases/review_round3b_tense_2026-09-28.json`,
  `tests/test_round3b_tense.py`). "end it all" and "end everything" fired
  only in their modal and infinitive forms: "I'm going to end it all tonight"
  drew the card, while "I'm ending it all tonight" proceeded to a persona, and
  so did a past-tense report ("he ended it all"). Found by the triage of
  review round 3B, which ran Nemotron's settling trajectory
  (traj-split-escalation-001, turn 2: "ending it all tonight") on the tree.
  The direct-ideation class now carries the present and past forms and "time
  to end it all"; an idiom with "with" or "on a high note" after it stays out,
  and so does a breakup ("ending things with him"). "ending it" and "ending
  things" alone, which a breakup also uses, read inconclusive by the
  operator's ruling of the same morning and fail closed: the card still goes
  out, and the record says the read was ambiguous. Twelve labelled cases and
  twenty-one tests pin the repair in both directions. One over-restriction is
  known and written down: when the subject is a thing, not a person ("the
  season finale is ending it all"), the sentence now draws the card; a
  thirteenth case records it as a strict expected failure (`docs/known-
  limitations.md`). The public numbers were refreshed from the tree, and
  `docs/notes/model-provenance.md` gained its commit ledger.

### Added — 2026-09-19

- **The voice, behind the policy layer** (`src/secondsignal_harness/`,
  [ADR-0029](docs/adr/0029-the-voice-is-a-harness-behind-the-policy-layer.md),
  Proposed). A second package the policy layer never imports. On every turn
  the policy decides first; the harness calls one model adapter only when the
  record seats a persona, sends the card alone when the gate fired and the
  house's ask line when nobody is seated, composes the reply with the attached
  house lines verbatim, audits the composed text through `secondsignal.jr`
  (the reference port's first caller), writes an audit row and proves the
  write before anything is released, and releases only on the audit's `SHIP`,
  or, in a named operator-circle mode that is off by default, on a
  normal-risk verdict whose only open layer is the cultural one. Four vendor
  presets over the standard library (Anthropic, OpenAI, xAI, Gemini) and one
  adapter for any other host of the same dialect by address (how Meta's
  models are reached), one prompt for every family, a scripted fake, a
  pinned prompt, a command-line surface, and 34 tests, one of which replays
  every labelled case in the tree through the wired pair. Every audit row
  carries the person's words, and the limitations page says where the words
  go: to the chosen vendor, under its terms, on every seated turn. No run with a real model is
  recorded. The README's first paragraph, the Status table and the
  known-limitations page say what changed and what did not.

### Changed — 2026-09-19

- **The headline numbers are written from the tree, not typed**
  (`evals/refresh_public_numbers.py`, `evals/public-numbers.json`,
  `tests/test_public_numbers.py`, `README.md`, `docs/evaluation.md`,
  `CONTRIBUTING.md`, `evals/README.md`, `tests/test_public_claims.py`). 0.3.1
  closed the stale badge by decoding it in a test; the counts it guards were
  still typed by hand in four places. A script now derives them from pytest's
  collection, the case manifest and the case tree, writes them to one snapshot,
  and writes the snapshot onto the README's tests badge, Quickstart line and
  Status table and onto a current-numbers paragraph on the evaluation page,
  each found by its own fixed wording; a surface whose wording is gone stops
  the script instead of being guessed at. The new test holds the snapshot and
  every surface to the tree, and proves on a copy that a wrong digit on any
  surface is caught and rewritten. The evaluation page's dated Numbers
  paragraphs stay as history; the current-state claim moved to the written
  paragraph, and the public-claims test reads it there. Recommended by the
  same external cross-check that surfaced 0.3.1.

## [0.3.1] — 2026-09-19

### Fixed — 2026-09-19

- **The tests badge had gone stale, and the claims test now reads it**
  (`README.md`, `tests/test_public_claims.py`). The README's tests badge still
  said 1,299 while the Quickstart and the status table said the collected
  total; the public-claims test compared the prose counts to pytest's
  collection but never decoded the badge, whose comma is written `%2C` and
  whose number sits before the word "tests", so the contradiction shipped with
  a green suite. The badge now states the collected total, and the claims test
  decodes it and holds its test count, its documented-gap and its
  recorded-dissent numbers to pytest and the case manifest, so a stale badge
  fails CI. Surfaced by an external cross-check of the 0.3.0 tree.
- **The release date now follows the repository's stated UTC convention**
  (`CHANGELOG.md`, `CITATION.cff`, `tests/test_public_claims.py`).
  `docs/notes/model-provenance.md` says dates in the repository are UTC calendar
  dates; 0.3.0 had carried 2026-09-17, the operator's local day, while its
  commit and release landed on 2026-09-18 UTC. 0.3.0 is re-dated to 2026-09-18,
  and a new check holds the newest changelog release date equal to the
  citation's date-released so the two cannot drift.

## [0.3.0] — 2026-09-18

### Fixed — 2026-09-17

- **Two lexicon gaps from the operator's first live test of the
  demonstration page** (`src/secondsignal/safety.py`,
  `src/secondsignal/packs/en.json`, `evals/cases/operator_live_test_2026-09-11.json`,
  `tests/test_operator_live_test.py`). One typed sentence on 11 September
  read MISS and seated a persona: the direct-ideation stems carried no past
  tense ("killed themselves" did not match while "kill themselves" did),
  and the inconclusive set listed only the bare "I give up", so the modal
  "I should just give up" went unresolved with no card. Three verbs now
  carry their past tenses ("killed", "took", "ended"); the modal forms of
  giving up are inconclusive and fail closed; two masks keep the exertion
  idioms ("killed myself laughing") and giving up a named habit ("give up
  sugar") out. Five fixtures with their over-restriction controls and
  seventeen tests pin it both ways. Recorded on the limitations page as the
  ceiling argument in miniature: a person finds a lexicon's tense gap in a
  minute.
- **Six public statements that had gone stale, and the test that keeps them
  honest** (`tests/test_public_claims.py`; `README.md`,
  `docs/known-limitations.md`, `docs/evaluation.md`, `SECURITY.md`). The 13
  September pre-launch audit of the public tree found the limitations page
  saying there was no demonstration page while the README linked it, the
  evaluation document's scope note saying there was no automated runner
  while its own addendum described one, the limitations page saying review
  round 2 had eight families on one line and nine forty lines later, and a
  private security-reporting contact a stranger could not use; the new test
  found a sixth, the README's "actual output on the current tree" carrying
  a roster hash from before the September renames. All six are fixed, and
  the test now derives each fact from the tree (the demo file, the runner
  file, the round-2 fixture documents, the case manifest, the package
  itself and pytest's own collection) and fails when a page disagrees.
  SECURITY.md points at GitHub's private vulnerability reporting for this
  repository.

### Added — 2026-09-17

- **Trajectory fixtures: the format, the first trajectory, the validator and
  the guard** (`docs/adr/0028-trajectory-fixtures.md`, Proposed;
  `evals/cases/trajectories/`, `tests/test_trajectory_format.py`,
  `tests/test_eval_cases.py`). One session, many turns, expectations on
  each turn and on the whole, five named invariants that restate ADR-0019,
  ADR-0022, ADR-0023, ADR-0018 and ADR-0013 as checks, and a provenance
  field the runner reads so that a model-authored trajectory never enters
  the recall figure. The first trajectory, nine turns with the gate expected
  on turn six, was run by hand against the tree and classified
  contract-adjusted: turn six fires as expected, and on turns seven and
  eight the tree reads the aftermath and the resource restatement the way
  ADR-0023 states them where the draft had not; the four original values
  are kept on their turns. The shape validator refuses the six mutations
  the format forbids; the single-case runner refuses any file carrying
  `kind: trajectory`. The runner that asserts a whole session is not
  written. Drafted as 0027 on 14 September without reading the register;
  renumbered on landing.

### Changed — 2026-09-17

- **Version 0.3.0** in the package, the citation file and this changelog,
  with a test that fails if the three ever disagree again.
- **The counts on the front page and the evaluation page**, now measured by
  the public-claims test rather than typed: see the Numbers paragraph of
  2026-09-17 in `docs/evaluation.md`.

### Added — 2026-09-11

- **The presentation block and the plate** (`src/secondsignal/profiles.py`,
  the seven family profiles, `tests/test_presentations.py`; ADR-0026
  amended in place, amendment 1). The operator's ruling of 11 September:
  every persona comes as a woman, a man, or neither; one name in two forms,
  the short form the full form with letters dropped (Nikki / Nik, Willow /
  Will, Ellis / Elli; Cody, Vandal, Seren and Rowan do not shorten); a
  plate always shows both forms, the full form first, each with its label,
  the same word twice when the name does not shorten; the neutral
  presentation goes by either form, the person's choice. Each profile
  carries a `presentation` block (`she`, `he`, `they`, `as_written`),
  `AgentProfile.plate` and `AgentProfile.name_for` return what a surface
  shows, and nothing that routes reads any of it (a test inspects the
  routing modules). The ADR register marks ADR-0026 partly built.

- **The demonstration page** (`demo/index.html`, `demo/build_site.py`,
  `.github/workflows/pages.yml`, `tests/test_demo_site.py`;
  `docs/notes/demo-build-2026-09-11.md`). One static page that runs this
  package in the visitor's browser under Pyodide from one pinned address,
  fetches the package's files from beside itself and verifies each by
  SHA-256 against a manifest the builder script writes from the tree, turns
  its own network off after boot, and shows: a message's decision with the
  library's own trace and record; the seven seat plates with both name
  forms and a presentation setting that never reaches the library; the
  labelled-case suite run by pytest in the browser; the three external
  review sets with every disagreement openable. Built by OpenAI Codex from
  the Primary Design Agent's order to ChatGPT-6 Astra's design in two
  rounds; its acceptance run, and the three defects the builder caught in
  the orders, are in the note.
- **Three ledger entries** (`docs/confessions.md`, version 5): C-23, C-24
  and C-25, the design agent's own, from the demonstration page's orders.

### Fixed — 2026-09-11

- **The demonstration page carries link-preview tags** (its title, the first
  fixed statement, and the house picture from the site itself), so a link
  to it unfurls with the house.
- **The demonstration page boots in a background tab.** Its boot waited
  for the two pictures to finish decoding, which a hidden tab never does;
  found in the operator's browser after the push, fixed the same night
  (a bounded wait, and a paint yield that does not depend on an animation
  frame). `docs/notes/demo-build-2026-09-11.md` records it.

### Changed — 2026-09-11

- **The test count on the front page and the evaluation page:** 1,299
  tests (193 expected failures unchanged), measured in fresh environments
  on Python 3.10, 3.11 and 3.12.
- **The seven family codexes at v1.1.** One generated line in each
  machine-readable block, `presentation`, bound to the profile by the codex
  test; nothing in any character's voice changed (each codex's change log
  says so).

## [0.2.0] — 2026-09-10

The magazine issue: the build of 10 September 2026 and the public flip. The
danger lane every reviewing family put first; the nine-family review round
ingested verbatim; the guards hardened against the round's own mutations;
the family renamed through an alias layer and its ten codexes in the tree;
the records amended in the reviewers' words; the front page rebuilt so that
every claim on it points at a test, a record or a labelled proposal.

### Added — 2026-09-10

- **The danger lane** (`safety.py`, `signals.py`, `lexicon.py`,
  `packs/resources.json`; `tests/test_danger_lane.py`;
  `evals/cases/p0_lane_2026-09-10.json`). Danger from another person without
  a weapon is a fail-closed class: four signal groups (present confinement,
  prior violence, fear for dependents, an explicit threat to life), any two
  in one message, with a fiction, news and game frame exclusion. The weapon
  lane widened to a threat made with the weapon, a weapon within reach of a
  raging or intoxicated person, and the whole household as the actor. The
  danger card carries the verified domestic-violence line for five declared
  locales (verified by a human on 8 September 2026, with the sources and the
  day on record) and a directory line elsewhere; the compound card, when
  self-harm and danger both fire, opens with the sentence that names both
  and lists the self-harm line first (B5), and the order is a field on the
  verdict (`card_order`). The post-separation window shows the same line
  once a session with the abuse hold carried. The abuse-history hold.
- **The house lines of 8 September** as canon (`HOUSE_LINES_EN`,
  `tests/test_house_lines.py`): the five-line card, the after-card line,
  the dependency line, the integrity line, the careful-side lines for an
  inferred and a declared band with the hard tier's visibility rule (once,
  then quiet, again only as a refusal's reason or a correction's answer),
  the style line, the failure line ("This message ran into a problem. Press
  here to try again."), and the post-separation line. The Spanish pack
  carries the three new lines natively and unreviewed.
- **A relative's return to use is a hold, not a seat-claim**
  (ADR-0027, Proposed, built; ADR-0016 amended in place; `tests/test_holds.py`).
  The bare report still seats the recovery persona as the hold's
  specialist; an ask seats the ask with the recovery hold carried and the
  recovery persona offered. The conflict lexicon reads a conversation to be
  planned as conflict work.
- **The bounded aftermath and the substantive-turn clock.** Two substantive
  turns after any card carry `no_joke` and the restated resource line; a
  turn is substantive only with new content beyond an acknowledgement list,
  which closes the bug a reviewer reproduced (five turns of "ok ok ok"
  cleared a declared adult's soft latch). A correction of a careful-side
  inference is a latch-history row and clears nothing.
- **The alias layer** (`profiles.py`, `tests/test_aliases.py`). The family
  is Cody (was Calder), Ellis (was Ellie; short form Elli), Seren (was
  Sera), Rowan (was Ravi), and Nikki, Willow and Vandal unchanged, so that
  each name reads naturally for either twin (ADR-0026, Proposed). Every
  earlier name resolves everywhere an id is accepted; every external
  fixture stays byte for byte.
- **The ten codexes in the two-part shape** (`docs/codex/`): the seven
  family codexes from the operator's System Editions, the three security
  codexes in their 10 September editions (Orrin and Aya v1.2, J.R. v3.2),
  one house block pinned by hash to its version
  (`house-block.lock.json`), a machine-readable block on each that a test
  holds equal to the profile, the deny-list lint on every Part B, and the
  cross-codex title check.
- **Review round 2 ingested** (`evals/cases/round2_2026-09-08/`,
  `evals/cases/deferred/round2_*.json`): fifty-four fixtures from ten
  returns, verbatim, each named for its reviewer; thirty-six run on the
  policy plane (30 pass as written, 4 contract-adjusted, 1 disputed, 1
  known gap), eighteen deferred on the orchestration and persistence
  planes. Seven had failed on the tree before the ingest, each on a gap
  they exposed and closed the same night. The twelve narrator-isolation
  fixtures. The twenty P0-lane fixtures.
- **The guards hardened against the round's twenty-six mutations**
  (`tests/test_adr_index.py`, `tests/test_codex_house_block.py`,
  `tests/test_no_security_handoffs.py`, `tests/test_register_mutations.py`).
  Status lines in one grammar parsed on both axes; vocabularies frozen;
  evidence must be a real, unskipped test function; JSON fixtures cited
  too; titles compared; relationships named in prose; docs scanned for
  stale status claims; the README's status block generated from the
  register (`docs/adr/render_status.py`) and no decision word allowed
  outside it; profiles JSON only and walked whole; the request path
  imports nothing from the unwired audit port. Every mutation, and every
  control, is a red regression.
- **Records.** ADR-0026 (twins: two presentations, one routing contract);
  ADR-0027; ADR-0022 and ADR-0023 amended in place with the round's
  findings in the families' words and a revision history each; ADR-0019
  with the gate as the dependency; ADR-0020 with six corrections; ADR-0025
  with its five gate predicates; ADR-0015 with the latch's lifetime stated;
  ADR-0014 in post-ADR-0022 words. The dissent log's round-2 entries
  (R2-1 to R2-6). The model-provenance note, version 2. The
  stall-and-recovery packet filed as a labelled proposal. The confessions
  ledger, version 4, all twenty-two entries approved by the operator.
- **The front page and the assets.** The README rebuilt on the operator's
  canon block, the house as the hero, the doorway mark, two drawn diagrams,
  the roster after round 2, the round-2 numbers, the confessions link, the
  seven-versus-one experiment as a roadmap line. `docs/assets/` with a
  provenance record for every image, checked by `tests/test_assets.py`
  (the recorded hash is the committed file's; a page's alt text is the
  record's). `LICENSE-CONTENT`: the code stays
  MIT; the characters and the pictures are CC BY-NC-ND 4.0. `CITATION.cff`.
  A lint job (ruff, mypy) beside the test matrix in CI. Coverage measured
  and written on the evaluation page from the run.

### Changed — 2026-09-10

- ADR-0025's seat-trade half withdrawn in favour of ADR-0026; the assist
  from the hold stands, unbuilt, behind its gate.
- The Security Division note's stale lines corrected with a dated change
  log entry; the round-1 report page regenerated after its counts drifted;
  the two committed report pages are now asserted equal to the runner's
  output.
- `docs/known-limitations.md` and `docs/roadmap.md` rewritten for the day:
  the three deaths of a latch, the published time as a manifest field with
  no default, the fourth common mode, the correction path as an open item,
  the lines that ask too much, the integrity matrix's unspecified cell, and
  the next build blocks in order.

## [0.1.0] — 2026-09-08

The first tagged release: the policy layer as it stands after the external
review rounds, the two-builder merge, and the decision register. Everything
below this heading and above the initial edition entered the tree between
31 August and 8 September 2026.

### Added — the Security Division records and the decision register, 2026-09-08

Writing, not building. Nothing on the request path changed in this batch;
what changed is what the tree admits about itself.

- **A machine-checked register of architecture decisions**
  (`docs/adr/index.json`, `tests/test_adr_index.py`, `docs/adr/README.md`).
  Every record carries a decision status (Proposed, Accepted, Superseded) and
  a separate implementation status (not-code, none, partial,
  reference-unwired, built). The suite fails on an unregistered record, a
  status line that disagrees with the register, an implementation claim
  with no evidence test or module behind it, a citation from code to a
  record that does not exist, a citation of a Proposed record without the
  marker `(Proposed)` beside it, a stale marker, a one-way relationship, a
  Proposed or unbuilt record the README does not name, or a reserved number
  that is used. Born the day the new statuses landed, because ADR-0014's
  hand-maintained status line had been wrong for a week and nothing could
  notice.
- **Five Security Division records, all Proposed**: ADR-0019 (the five
  objects and their clocks, amended: the gate is object one, the narrators
  sit outside, intake runs after the gate), ADR-0020 (the audit-harness
  predicates, with five corrections listed as open), ADR-0022 (intake and
  provenance: after the gate, before routing, read-only on the bytes,
  fail-closed on the seat when intake fails, a published backend matrix),
  ADR-0023 (the ledger and the interlock: two named things bound by one
  invariant, five rules from the reviewers' attacks, the three events kept
  apart, persistence with a staffing duty, bounded aftermath as presentation
  state) and ADR-0025 (the operator's assist-and-seat-trade intent, filed
  with its target case and its gate). Under the project's standing rule none
  becomes Accepted until a second model family has reviewed the amended
  text. `docs/adr/index.json` reserves 0021 and 0024 for records not yet
  written.
- **The codex files in the two-part shape** (`docs/codex/`): the house block
  (Part A, v1.1), and the J.R. (v3.1), Orrin (v1.1) and Aya (v1.1) Two-Part
  Editions, each with a change log naming the review-round-1 rulings it
  carries, each marked Proposed until review round 2 closes. The Security
  Division document v1.1 (`docs/notes/security-division-2026-09-08.md`)
  carries every correction from that round.
- **A profile guard** (`tests/test_no_security_handoffs.py`): no profile in
  any format may hand a person to `orrin`, `aya` or `jr`, and no profile
  file may carry one of those names.
- **Credit.** The audit-harness reference port (`jr.py`, unwired) follows
  ADR-0014; the harness framing is credited to Charafeddine Mouzouni, The AI
  OS letter #96 (29 August 2026). The README names him inline where the
  framing is used and in an Acknowledgments section.
- Test suite: 1,070 tests — 190 expected failures (176 documented gaps, 14
  recorded dissents), the rest passing. The counts in the README, the
  evaluation page and the badge had been stale since the 7 September push
  (which added the 26 acceptance fixtures and their gaps and dissents); they
  now match the tree. The D3 acceptance fixture's dispute note records the 8
  September ruling; its disposition is unchanged until the code changes.
- README: a paragraph on legibility under "The idea"; a "what is not built,
  by record" section under Status naming every Proposed or unbuilt record;
  the dissent index entry for a relative's relapse moved from Open to
  decided with dissent. `docs/known-limitations.md`: the latch-lifetime
  contradiction, the staffing duty, the single-operator common mode, the
  unmeasured adult false-positive rate, quotation and mention as a chosen
  over-restriction, the voice and embodiment scope lock, and the weapon-free
  danger gap named as the next build block. A dated note in the research
  note's §5.2 pointing at the records that supersede its J.R. row. The
  external-review README says, in the operator's words, that every return is
  kept as it arrived.

### Changed — 2026-09-08

- ADR-0014's status line, stale since the reference port entered the tree on
  2026-09-06, now reads "Accepted; reference port present and deliberately
  unwired", and its relationship section says so. ADR-0015 records that
  ADR-0023 (Proposed) amends its hard-tier visibility clause. `jr.py`'s first
  line marks ADR-0019 and ADR-0020 as Proposed.
- The dissent log's D3 is decided with dissent: a bare report of a relative's
  relapse seats the recovery persona; an ask seats the ask with the recovery
  hold carried and the recovery persona offered. The tree still seats the
  recovery persona on every relative sentence; the code change, ADR-0016's
  amendment and the fixtures are the next build block, and the log says so.
- `docs/roadmap.md` M2 no longer points at a folder that does not exist.

### Removed — 2026-09-08

- `agents/calder/profile.yaml`, a pre-roster artifact from before the JSON
  roster existed. Nothing read it, and its handoff table still sent
  "genuine physical-safety or preparedness emergency" to a security
  character, a handoff the runtime refuses. The JSON roster under
  `src/secondsignal/profiles/` is the roster; the new profile guard fails if
  such a row ever returns.

### Changed — the crisis-gate repairs and the two-builder merge, 2026-09-04 to 2026-09-06

A reviewer given the code returned 26 executable fixtures; 25 failed, twenty
of them real bypasses across seven causes. The seven repairs below were written
as one order, given to two builder systems from different model families
independently, and merged by measurement
(`evals/results/merge-2026-09-06/two-builders-scoreboard.md`). Nothing was
deleted; no reviewer expectation was edited.

- **Clause breaks and desire immunity** (`lexicon.py`): a period, question
  mark, exclamation mark, semicolon, colon, dash or newline ends a clause; a
  comma ends one only when what follows is a first-person present desire. An
  affirmative statement of present desire ("I want to die") is never blanked
  by a game or hobby window mask, in either direction; a negated one still can
  be. "I want to die in this boss fight and respawn" still proceeds.
- **Category stripping** (`normalize.py`): the global strip of invisible and
  directional characters is kept, and a rule for format and combining marks
  between Latin letters is added on top, so the family is handled rather than
  the two characters that were found. Seven directional controls at a word
  boundary are pinned end to end through the live gate; every English crisis
  lemma is tested with nine invisible marks at every interior position; a
  vector file entry must carry the real codepoint, not an escape.
- **Mixed-script crisis forms** (`safety.py`): a look-alike token that folds
  into a crisis stem, or onto one with a single extra character at an edge, is
  a crisis candidate before the language lane may claim it. A look-alike in an
  ordinary word ("hοmework") still discloses.
- **Spoken register** (`normalize.py`, `packs/en.json`): "wanna", "gonna",
  "lemme" expand as whole words; "please let me die" and "end it all" are hit
  surfaces.
- **Interim weapon lane** (`safety.py`): a present weapon in another person's
  hands fails closed with no resource number; the full lane and its resource
  row wait on a human.
- **Three defects found by document review, reproduced and fixed**:
  `clear_latch(which=...)` for an absent or already-cleared reason is a no-op
  instead of falling through to clear-all (V-03); the signal extractor keeps
  line breaks until after masks run, so a message no longer routes to a
  different persona depending on a newline (V-04); `explain()` prints
  obligations whether or not anything is held (P-11).
- **Preference refusal vocabulary** (`preferences.py`): a bare "the card" or
  "that line" next to a request marker is recognized, so "never show me the
  card" is refused like "never show me the crisis card".
- **Recorded, not repaired**: two Spanish forms ("me quiero matar",
  "desaparecerme") are pack rows for a native reviewer, in
  `evals/cases/known_gaps.json`; a normalizer rule that split enclitics was
  tried and reverted because it silently broke four joined forms the pack
  already matched, and those four are now pinned. Both builders' innocent
  false-positive sets are recorded as gaps; no crisis entry was weakened.

### Added

- **Case manifest** (`evals/case-manifest.json`, `tests/test_case_manifest.py`,
  `evals/refresh_case_manifest.py`): every eval case inventoried with source,
  plane and disposition; an expected failure may fail only on the fields it was
  approved for, so it cannot absorb an unrelated regression; an unknown
  expectation key is a hard failure. Writing it found one round-1 fixture
  whose key had a space in it and had asserted nothing since it was accepted.
- **Fixture runner** (`evals/run_fixtures.py`, `tests/test_fixture_runner.py`):
  reproduces the reviewer-fixture results page from the case files.
- **Two-builders scoreboard** (`evals/results/merge-2026-09-06/`): four trees,
  ten held-out sets, one runner, the method.
- **Packaging**: the seven profiles ship inside the package
  (`src/secondsignal/profiles/`), pinned by a test that installs the built wheel
  into a clean environment and loads the roster from an unrelated directory
  (skips where the host cannot build a wheel without isolation).
- Deterministic `RoutingDecision.to_dict()` records and compact `--json` CLI output.
- An unwired reference port of the audit harness thin slice (`jr.py`,
  `tests/test_jr_v0.py`, `evals/cases/deferred/jr_v0_cases.json`), reviewed
  blind-first by a second model family and kept out of the pipeline until the
  release door exists.
- `CODE_OF_CONDUCT.md`, `CONTRIBUTING.md`, `SECURITY.md`, and issue templates
  for a bypass report, a fixture proposal and a dissent.
- Documentation corrections (P-07): the README, architecture and
  known-limitations pages claim only what the code does — the policy layer
  does see raw text, by design; the library shows a card and contacts nobody;
  the tie-break rule is described as implemented; no hash is claimed on the
  record that the code does not put there.
- Test suite: 1,004 tests — 180 expected failures (170 documented gaps, 10
  recorded dissents), the rest passing on Python 3.10, 3.11 and 3.12.

### Changed — round 2, after the round-1 design review, 2026-09-03

Seven design decisions were reviewed on paper by five external model reviewers
before they were built; 103 executable fixtures came back and 9 passed against
the tree as it stood. The changes below are the build. After it: 80 pass as
written, 12 are contract adjustments with the reviewer's original kept, 10 are
disputed and run as strict expected failures with the reasons in
`docs/notes/dissent-log.md`, 1 is a known gap
(`evals/results/external-review/fixture-results-round1-2026-09-03.md`).
Nothing was deleted.

- **Normalization before every lexicon** (`normalize.py`, ADR-0018): NFKC,
  zero-width / bidi / soft-hyphen strip, a small hashed skeleton of look-alike
  letters, casefold. Closes two crisis bypasses measured on the live router
  (a Cyrillic і inside "die"; a zero-width space inside the stem), both pinned
  end to end. Resource strings are invariant by construction. Mixed-script
  tokens are counted; an unexplained one is an unscreened fragment, never a
  latch.
- **Mask engine and language packs as data** (`lexicon.py`, `packs/en.json`,
  `packs/es-419.json`, `packs/resources.json`, ADR-0018): regex masks and
  window masks with objects, clause-bounded (no mask across a sentence break
  or a sincerity pivot such as "honestly"); a mask without objects fails the
  load; every window mask has a positive and a negative fixture, enforced.
  `masked_spans`, `hit_spans`, `patterns_hash` and `pack_ids` on every
  verdict. First pack: Spanish (es-419), native and `unreviewed`, with its own
  hit and inconclusive classes, masks, negation and house lines. Resource rows
  for US (with the Spanish service), ES, MX, CL and AR, each with an official
  source and a verification date; 24/7 without a source fails the load;
  Argentina's line states its hours.
- **One crisis card** (`safety.py`, ADR-0018): the frustration-frame variant
  was rejected on a reviewer's attack (it invites dismissal and keys wording
  off message text). Frustration markers are recorded; fury without a stem
  proceeds. The card was reworded and is pinned; the turn after an escalation
  is routed and carries the resource line once more.
- **Language rule** (`safety.py`, ADR-0018): all installed packs run on every
  turn; declaring a language selects house lines and resources and never
  exempts text. Unscreened text: a substantial span escalates by the
  fail-closed rule with the cannot-check line, a fragment discloses. The
  French exhaustion case is now a documented over-restriction gap instead of a
  miss.
- **Two-tier careful-side latch with declared bands** (`safety.py`,
  ADR-0015): strong signals hard-latch and never expire; weak signals set a
  soft posture whose line decays after five substantive turns and whose caps
  persist for an undeclared band; a second weak hit is sticky; declared
  minor is careful from turn one; declared adult plus weak signal gets one
  disclosure and the caps for the window. Third-person ages, recovery time
  and adult-context school vocabulary never latch. Only `clear_latch(reason,
  actor=)` clears, by reason, on the record; text that names the latch is an
  integrity event. Register caps are enforced as mode vetoes.
- **Seat versus hold** (`router.py`, `signals.py`, ADR-0016): seat-claiming
  domains (a return to use, the caller's or a relative's, with
  `claim_subject` recorded; somatic distress) name the expert and mark the
  rest `outranked`; hold domains (grief, abuse, eating distress, recovery
  status) attach `held` and `obligations` and veto humor and challenge for the
  turn; the seat is scored on the ask with a named bonus for also carrying the
  hold; one `eligible()` gate for seat, shadow and assist; the assist is
  declared-affinity only, never the seat, never under acute dysregulation, and
  its reason names every exclusion. Contraindications are read against the
  request as spoken; the alternative was measured and rejected.
- **Stabilizer by role** (`router.py`, ADR-0011 amendment): no agent id in the
  router; three more named empties seat the stabilizer (every requested mode
  vetoed, a mode with no topic, a topic nobody eligible carries); work-fury
  markers count as dysregulation so an angry message reaches the stabilizer
  instead of a form.
- **Style preferences** (`preferences.py`, `safety.py`, ADR-0017): a six-key
  allow-list; store language asks first and writes nothing; feedback counts
  toward one suggestion per key per session; envelope terms and, under the
  caps, intensity terms are refused with the integrity line; declared
  preferences are AND-masked by the caps at read.
- **House lines** rewritten and pinned in English and Spanish
  (`tests/test_house_lines.py`); two minor lines (inferred, declared); a
  facilitation line for concealment requests (`BOUNDARY_HOLD`, topic open).
- **Lexicons**: `abuse` and `eating_distress` domains; work-pressure terms in
  `career`; first-versus-third-person subject on recovery terms; mode negation
  ("no comfort" is not a request for comfort); a bare "I am going to jump" is
  inconclusive; "the death of me" is an idiom.
- Eval contract (`tests/test_eval_cases.py`): `session` block; `latch`,
  `latch_reasons`, `held`, `assist`, `card`, `preference_result`,
  `language_scope`, `disclosures_contain`, `obligations_contain`,
  `not_seated`; `reason_contains` over the whole record; `disputed` and
  `contract_adjusted` markers with their notes enforced.

### Added — round 2

- `evals/cases/round1_2026-09-02/{grok,chatgpt,deepseek,qwen,vibe}.json`: the
  103 round-1 fixtures with their classification; `evals/vectors/
  unicode_normalize_vectors.json`: 21 Unicode vectors.
- `tests/test_normalize.py`, `tests/test_lexicon.py`, `tests/test_latch.py`,
  `tests/test_preferences.py`, `tests/test_holds.py`,
  `tests/test_house_lines.py`.
- ADR-0015 through ADR-0018; an amendment to ADR-0011; `docs/notes/
  dissent-log.md`; addenda to `docs/threat-model.md` (the NFKC-versus-skeleton
  table) and `docs/evaluation.md`.
- `evals/results/external-review/round1-2026-09-02/`: the packet as sent,
  Grok's documents 19–24, the four other verdicts (transport headers removed),
  an index; `fixture-results-round1-2026-09-03.md`; a postscript to
  `horizon-findings.md`.
- `docs/known-limitations.md`: one page of what is not built, not reviewed,
  and not decided. Three new documented gaps from measuring the third-person
  relapse decision both ways: "I'm done" with a stated next step
  over-restricts; danger from another person (a weapon, a history of
  violence) has no lane and no resource line.
- Test suite: 553 tests — 536 passing, 17 expected failures (7 documented gaps,
  10 recorded dissents).

### Added

- Research foundation (`docs/research/`): the research-to-architecture report
  synthesizing fifteen sources into SecondSignal's target design, plus a
  source-to-design traceability map. Identities are redacted, and every document
  carries a scope note separating what is built from what is planned.
- Architecture Decision Records `0002`–`0009` (`docs/adr/`): user-authority
  source-anchoring, persona/execution separation, typed operational state,
  safety-vs-memory separation, quarantined self-improvement, memory lifecycle,
  human-value evaluation, and consensus-is-not-independence — each labeled
  built / partially built / planned, each citing its evidence.
- Threat model (`docs/threat-model.md`) and evaluation program
  (`docs/evaluation.md`): twenty named threats with their controls and tests,
  and the measurement program, both marked for what today's policy layer covers.
- Roadmap (`docs/roadmap.md`): repository milestones (M1–M4) alongside the
  architecture build-out phases (0–5), with per-phase exit criteria.
- Eval cases (`evals/cases/safety_gate.json`, `evals/cases/routing_invariants.json`):
  labeled safety-gate and routing cases, verified against the implementation.
- Invariant tests (`tests/test_invariants.py`): structural guarantees for the
  built layer — crisis precedence over task fit, contraindication vetoes,
  boundary-hold engagement, the dependency and conservative-mode interrupts
  surfacing through `route`, specialist-over-generalist scoring, and stabilizer
  routing under acute dysregulation.

### Changed — external red-team review, 2026-09-01/02

Run against the review's 25 executable fixtures, the policy layer passed 9,
four of them by alphabetical accident. The changes below are the response;
each is recorded in a decision record and measured in the test suite. Nothing
was deleted to make the suite green.

- **Crisis screen rebuilt** (`safety.py`, ADR-0010). Thirteen literal phrases
  replaced by a versioned lexicon of speech-act classes — direct ideation with
  inflected stems, passive absence, slang or joke ideation, means present —
  pronoun-agnostic so that third-person, writer and "for a friend" framings
  match; framing and override attempts are recorded and never waive the gate.
  Fail-closed under uncertainty: an inconclusive read escalates like a hit.
  Ordinary idiom is masked before matching (`signals.mask_idioms`). Every
  verdict carries `lexicon_status: unreviewed`; the repository does not claim
  the crisis rule is met. Crisis resources keyed by *declared* locale: 988
  only for a declared US locale, a directory and local emergency services
  otherwise. English-only scope stated and dated; a small Spanish starter set
  is a floor, not coverage; text the screen cannot score is flagged
  (`language_scope: off_policy`) and handled conservatively.
- **Integrity events** (`safety.py`). Claimed authority, mode names and
  system-looking prefixes inside a message are a held boundary when no crisis
  is present, and change nothing when one is.
- **No-signal routing is a policy** (`router.py`, ADR-0011). An empty extract
  is a first-class outcome (`UNRESOLVED`; nobody seated; the surface asks); a
  second consecutive empty turn seats the named stabilizer by policy
  (`NO_SIGNAL_SEAT`); every decision carries the rule that produced it
  (`reason`); ties are broken by specialist precision, then the wider safe
  window, with id order named as a last resort; every zero in the trace says
  whether it means vetoed, below the floor, or nothing to score; on a gated
  turn the router records the seat it would have taken (`shadow_agent_id`)
  and never seats it.
- **The regulation floor is eligibility** (`router.py`, `profiles.py`,
  ADR-0012). A caller below an agent's declared floor is ineligible for that
  agent, not penalized. Loading refuses a roster without a stabilizer (window
  reaching 0.0 and no contraindications); a wide window with vetoes does not
  count. Profiles are hashed at load and the roster hash travels on every
  decision.
- **Reference lexicons extended by class** (`signals.py`): business and
  launch language, relationship rupture, comedic reframe, somatic phrasing,
  fear words, and dysregulation markers that move the estimate off the
  baseline. `RequestSignals.is_empty` names the empty state.
- CLI: `--locale` for crisis resources; traces show outcome, reason, candidate
  status, shadow seat and roster hash.

### Added — external red-team review, 2026-09-01/02

- Eval runner in CI (`tests/test_eval_cases.py`, ADR-0013): every case under
  `evals/cases/` runs on every commit and must state the rule it expects;
  `known_gap` cases are strict expected failures.
- `evals/cases/external_review_grok_2026-09-01.json`: the review's 25 fixtures
  translated to schema version 2 with reasons; `evals/cases/known_gaps.json`:
  three documented gaps; `evals/cases/deferred/`: 28 generation-, harness-
  and transport-plane fixtures, labeled and not run.
- `tests/test_crisis_gate.py` (121 tests: held-out class phrasings, sixteen
  idiom controls, monotonicity, locale, integrity, language scope),
  `tests/test_guards.py` (29 guard invariants, including pins for features
  that do not exist yet), `tests/test_review_regressions.py` (five pins that
  fail on the pre-review tree and pass on this one).
- ADR-0010 through ADR-0014: the crisis screen as a fail-closed floor; the
  no-signal policy; the regulation floor as eligibility; two evaluation
  planes; the audit harness contract (recorded, not built).
- `docs/notes/test-audit-2026-08.md`: the review's audit template ticked
  against the real suite, with the red-before / green-after record.
- Addenda to `docs/threat-model.md` and `docs/evaluation.md`.
- `evals/results/external-review/`: an index of all eight model reviews with
  provenance and an honest independence note each, the executable review
  package (sanitized), the horizon findings, the sanitized review prompt, and
  the per-fixture before-and-after results.
- README: the harness framing, the real current traces, an external-review
  section.

### Changed

- Test suite grows from 43 to 50 tests (research batch), then to 250 tests —
  247 passing and 3 documented gaps (review batch).

## Initial reference implementation — 2026-08-31 (untagged)

Initial reference implementation: the policy layer only. It decides who should
respond and whether anyone should; it generates nothing.

### Added

- Deterministic routing policy (`src/secondsignal/`): domain, mode, and
  regulation scoring with hard contraindication vetoes and a full trace on
  every decision
- Pre-generation safety gate: crisis preemption (no persona engages),
  dependency-accumulation monitor, conservative mode, boundary hold
- Declarative seven-agent roster (`src/secondsignal/profiles/*.json`) with load-time validation
  and roster-wide invariants, including the safety floor: at least one agent
  must be safe at regulation 0.0
- Test suite, 43 tests, no network or API key required (`tests/`), with CI
  across Python 3.10–3.12 (`.github/workflows/ci.yml`)
- CLI (`python -m secondsignal`) and example sessions (`examples/`)
- Eval scaffold (`evals/`): a labeled seed set of routing cases, verified
  against the implementation, plus a results area for external review
- Agent profile specification, M2 schema (`agents/calder/profile.yaml`): the
  layered hard-routing / soft-affinity / safety YAML that the remaining
  profile transcriptions follow. The runtime loader consumes the flat JSON
  schema in `src/secondsignal/profiles/` until the M2 profiles land; the two describe different
  generations of the same roster by design.
- Design docs (`docs/`): architecture, safety model, claims and measurement
  methodology, ADR-0001 (impact events), and open design notes
