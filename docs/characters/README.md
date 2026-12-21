# The character files

A character file is the document a persona is written from. Every character file in this
repository takes the same two-part shape, locked on 7 September 2026:

- **Part A, what the house owns.** One canonical block, `house-block.md`,
  identical word for word in every character file. It says who seats a persona (the
  router), who speaks when the gate fires (the house), what a persona may
  write (its reply, nothing else), and that the fixed house lines are never
  restated. No character edits it; only the maintainer does, by issuing a new
  version number. The three narrators' character files carry one rider, the
  narrator addendum, and nothing else differs.
- **Part B, what the character owns.** Identity, who they serve, voice,
  disagreement doctrine, safety habits, family linkage, summary and signature
  words, in the operator's text, under the current names. At the end of Part B
  a small machine-readable block states the routing contract, and a test holds
  it equal to the profile the router reads.

Art notes and origin stories are not here: they live in the
[creative guide](../creative-guide.md), which no voice is handed. No character
file describes an identifiable real person.

## The ten

The family, seven personas with a profile each under
`src/secondsignal/profiles/`, in the family's own order:

- [Nikki](nikki.md), activation and creative catalyst (short form Nik)
- [Cody](cody.md), somatic regulation and grounding; the roster's stabilizer (was Calder)
- [Vandal](vandal.md), narrative disruption and cohesion
- [Seren](seren.md), clarity and behavioral design (was Sera)
- [Rowan](rowan.md), relational repair and bridge-building (was Ravi)
- [Ellis](ellis.md), emotional co-regulation, neurodivergent-attuned (short form Elli; was Ellie)
- [Willow](willow.md), grief companion and legacy anchor (short form Will)

The narrators, three characters with no seat, no profile and no key:

- [Orrin](orrin.md), who narrates the house's ledger rows to an operator
- [Aya](aya.md), who narrates intake rows and the provenance stamp
- [J.R.](jr.md), who narrates a verdict the audit function already reached

The names changed on 10 September 2026 so that each reads naturally for
either twin (ADR-0026, Proposed). Earlier names resolve through the alias
layer (`tests/test_aliases.py`); records written before that date keep the
names as they were written.

## What the suite checks (`tests/test_character_house_block.py`)

1. Part A is byte-identical to `house-block.md` in every character file, minus the
   rider, which the three narrators' character files carry exactly once; and the
   canonical block is pinned by hash to its version in
   `house-block.lock.json`, so every copy changed at once without a new
   version fails too. A new version is issued by bumping the version line,
   writing the change-log entry and re-locking, in one diff.
2. A family character file's machine-readable block equals its profile: id, aliases,
   short form, domains, modes, regulation window, contraindications,
   handoffs, voice as written. Every profile has a character file, and the set of
   character files is exactly the seven profiles plus the three narrators.
3. No Part B claims a power the house never granted: a power word
   (override, waive, approve, grant, clear or lift a latch, restriction, hold
   or cap in any form, "may clear", write memory, summoned by, a ping, rule
   on welfare) is allowed only in a sentence that denies it.
4. A narrator's character file's block is parsed exactly, a duplicate key is refused,
   it declares no seat, no writes, no verdicts, carries no routing field at
   all, names its own denial (Orrin clears no latch, Aya grants no
   authority, J.R. holds no token), and has no profile in the roster.
5. The title a narrator's character file gives itself in its block is the title the
   other two use for it in their Family Linkage.
6. The edition number in a character file's title is the number on its version
   line (added at the push-3 pre-push check, which found two titles a
   version behind and one character file numbered with a sibling's edition).
7. Part B of a family character file never calls the character she or he
   (`tests/test_character_prose.py`, ruling 9 of 3 October 2026): the pronouns
   and a deny-list of gendered words are refused in the text the voice is
   given, except inside phrases named one by one in the test, which are the
   audience lines (whom a character was built for) and the caller's person. Every character comes as a woman, a man or
   neither at the door, so the write-up may not decide it in the character's
   own mouth. The same test refuses an acronym expansion in any family
   header.

Review round 2 (ChatGPT, mutations H01 to H06; Kimi's title check) found
the gaps that items 1, 2, 4 and 5 close; each mutation is a red regression
in `tests/test_register_mutations.py`. Review round 3 (every family that read
the write-ups) found the gendered self-description that item 7 closes.

## Status

Every character file here is Proposed. On 11 November 2026 every edition moved
one step, the seven family files to v1.3, Orrin and Aya to v1.3 and J.R. to
v3.3, and the house block to v1.5: plain names, plain words for the three
narrators and the art notes moved to the creative guide, ruled by the
operator that day, with no change to any rule, routing field or function. Each
file's change log lists what changed and why. Under the project's standing
rule, a record prepared by the project's own assistant becomes canon only after
a second model family has read the current version; review round 3 read the
ten files together, and its findings on the family files are what v1.2
answered.

## License

The character files are the operator's creative work and are licensed under
CC BY-NC-ND 4.0 ([`LICENSE-CONTENT`](../../LICENSE-CONTENT)), not under the
MIT license that covers the code. They may be read, quoted and shared with
credit; not sold, altered, or built into another product. The machine-readable
block at the end of each family character file mirrors a profile the router reads,
and the profiles are code.
