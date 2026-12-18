# R1. When does help turn into independent mastery?

**Working recommendation, untested.** Offer help openly, let the player decline it and withdraw it once the player has demonstrated the rule. Judge mastery on a final test that is identical for every player, followed by a moved landing point with all help removed. Completion time under help is excluded as evidence of transfer.

Roadmap entry [R1](../roadmap.md#r1), research area *Difficulty curves, adaptive challenge and mastery*. Drafted on 2026-12-17 for `research/studies/r1-difficulty-mastery.md`.

## 1. Research question and scope

**Question.** When does help turn into independent mastery? The pass starts from [B107](../../designs.md#b107) and [B114](../../designs.md#b114). It compares a fixed difficulty curve, optional rehearsal and a slower approach offered after repeated misses.

**Status.** Every corpus entry linked from this study, new or existing, has `audit_status` set to `unaudited`. **No playtests have been run.** No game was replayed, no footage was reviewed and no interview was reread for this pass. The study relies on the catalog rows as they stood on 2026-12-17.

**In scope.** The study covers one movement rule, a dash restored by landing, taught under three kinds of help. The final test stays identical. The transfer test moves the landing point and removes help.

**Out of scope.** The study excludes catch-up behaviour for computer opponents, which `stagger-catch-up` covers. Cue channels belong to [R2](../roadmap.md#r2). Help between human teammates belongs to [R3](../roadmap.md#r3). Paid skips and boosts belong to [R6](../roadmap.md#r6).

**Evidence classes.** A credit in `games.csv` is a source fact about a release. The study focus beside it is an editorial proposal. A comparison in `mechanics.md` is an original hypothesis with a chapter locator. An interview row in `war-stories.csv` paraphrases what a developer reported. None of these is a playtest.

## 2. Referenced games, comparisons and interviews

### Credited games

Titles, years and platforms are the credited values in [games.csv](../genre-atlas/games.csv). The focus column is verbatim.

| ID | Credited title | Year | Platform | Study focus | Use here |
| --- | --- | --- | --- | --- | --- |
| G002 | Super Mario Bros. | 1985 | NES | carry momentum across gaps | B107, D06 |
| G004 | Celeste | 2018 | PC | reset a dash on landing | B107, D06, B115 |
| G028 | Gran Turismo 2 | 1999 | PlayStation | qualify through licence tests | B115, B117, `disclose-adaptive-scaling` |
| G032 | Driveclub | 2014 | PlayStation 4 | compete against a recorded challenge | B115, `disclose-adaptive-scaling` |
| G087 | Bishi Bashi Championship Mini Game Senshuken | 1996 | Arcade | recognise a new rule immediately | B116, counterexample X5 |
| G153 | Crash Bandicoot | 1996 | PlayStation | time jumps along a constrained route | Atlas match for W13 |
| G161 | Super Meat Boy | 2010 | PC | retry a short hazard sequence quickly | B114, D06, B115, `rehearse-at-real-tempo` |
| G162 | Prince of Persia | 1990 | DOS | account for the run-up before jumping | D06, version match for W12 |
| G163 | Geometry Dash | 2013 | PC | learn a fixed obstacle sequence by ear | B114, `rehearse-at-real-tempo` |
| G173 | Yie Ar Kung-Fu | 1984 | Arcade | read a sequence of distinct opponents | B116, `combine-lessons-before-the-test` |
| G191 | Street Fighter | 1987 | Arcade | discover special inputs | Counterexample X5 |
| G224 | Super Metroid | 1994 | Super NES | learn traversal techniques in familiar rooms | B107, `combine-lessons-before-the-test` |
| G230 | Cuphead | 2017 | PC | learn boss phases and parry selected attacks | B114, D05, B116, two new slugs |
| G258 | GoldenEye 007 | 1997 | Nintendo 64 | adapt a route to extra difficulty objectives | B116 |
| G507 | Amnesia: The Dark Descent | 2010 | PC | break sight without fighting | D19, atlas match for W22 |
| G517 | Risk of Rain | 2013 | PC | trade scavenging time against rising difficulty | B117, `disclose-adaptive-scaling` |
| G522 | Dead Cells | 2018 | PC | choose a route around the current build | B117, atlas match for W17 |
| G536 | Super Mario Maker 2 | 2019 | Switch | author a course and prove it can be cleared | B117 |
| G550 | Spelunky | 2012 | PC | budget ropes and bombs against the unknown | D19, counterexample X3 |

**Version notes.** The catalog records a credited year and platform and no build, patch or revision number. This study adds none. The register marks W12 as a version match for G162, so the interview and the 1990 DOS credit may concern different releases. N230 names *Super Mario Maker* in the narration. G536 credits *Super Mario Maker 2*. They are separate rows.

### Comparisons

Locators are the chapter starts recorded in [mechanics.md](../genre-atlas/mechanics.md).

| ID | Title | Locator | Games named in the cue |
| --- | --- | --- | --- |
| D05 | Let players read the escape route | C07 at 00:20:07, C08 at 00:25:18, C13 at 00:44:04 and C14 at 00:46:23 | G005, G236, G107, G230 |
| D06 | Price a failed jump in learning time | C09 at 00:27:04 | G002, G162, G161, G004 |
| D08 | Decide which action owns the beat | C16 at 00:54:24 and C37 at 02:01:23 | G274, G498, G279, G280 |
| D16 | Let the player bring the key back in their head | C09 at 00:27:04, C33 at 01:42:10 and C35 at 01:53:19 | G164, G497, G488, G559 |
| D19 | Change what death costs | C36 at 01:57:43 and C37 at 02:01:23 | G504, G507, G550, G516, G518 |

### Interviews

Archive dates and cues are the values in [war-stories.csv](../genre-atlas/war-stories.csv).

| ID | Subject | Archive date | Interview cue | Related comparison | Atlas match |
| --- | --- | --- | --- | --- | --- |
| W12 | Prince of Persia | March 17, 2020 | Mirror and Shadow Man | D06 | version G162 |
| W13 | Crash Bandicoot | February 27, 2020 | Boulder chase camera | D06 | G153 |
| W17 | Dead Cells | July 17, 2019 | Late jump and near landing | D06 | G522 |
| W22 | Amnesia: The Dark Descent | April 16, 2019 | Low sanity and failure conditions | D19 | G507 |
| W30 | Serious Sam | October 3, 2018 | Playable demonstration of the intended game | D05 | new |

### Narrated mentions

These rows in [mentions.csv](../genre-atlas/mentions.csv) locate a name in the captions. They record no rule, so none is used as evidence below.

| ID | Name | Reference type | Chapter | Caption cue |
| --- | --- | --- | --- | --- |
| N042 | WarioWare | series or group | C06 | 00:19:37 |
| N048 | Furi | title reference | C07 | 00:24:34 |
| N049 | Returnal | title reference | C07 | 00:24:34 |
| N054 | Nine Sols | title reference | C09 | 00:34:32 |
| N170 | Demon’s Souls | title reference | C28 | 01:26:52 |
| N230 | Super Mario Maker | title reference | C39 | 02:08:14 |

## 3. Observed rules

Each line restates a catalog record and names its evidence class. Recorded means present in the catalog. This pass verified none of the records independently.

- **O1, comparison D06.** Celeste turns a room into repeated experiments with one scarce dash. Super Meat Boy lets the player test a new line almost immediately.
- **O2, comparison D06.** The first Mario course puts a moving power-up on a path where a novice can discover the effect of contact. The reading notes in `mechanics.md` cite Nintendo’s *Iwata Asks*, *New Super Mario Bros. Wii*, volume 1, section 4, for the teaching intent.
- **O3, comparison D06.** Prince of Persia asks for a measured run-up.
- **O4, comparison D05.** Cuphead gives particular projectiles extra value by letting a player deliberately parry them.
- **O5, comparison D19.** Spelunky changes the next layout while retaining the rules. Frequent deaths in a game without fighting risk turning fear into route rehearsal.
- **O6, comparison D16.** The comparison turns on what a knowledgeable player can do in a fresh save.
- **O7, interview W17.** A short grace period after leaving a ledge and assistance on near landings protect the intended jump.
- **O8, interview W13.** Reversing the camera made the pursuer visible while shortening the view of upcoming terrain.
- **O9, interview W22.** A hard consequence for low sanity created difficulty problems. The team retained sensory effects while removing that specific failure condition. The study notes in `war-stories.md` add that this concerns sanity specifically and that other dangers remain.
- **O10, interview W12.** Reusing the hero’s silhouette produced a rival who could interfere with the player’s plans.
- **O11, interview W30.** A representative playable level communicated the distinctive experience before the full game was complete.
- **O12, study focus.** The focus strings for G028, G032, G087, G173, G191, G224, G258, G517, G522 and G536 are as listed in section 2.
- **O13, existing designs.** B107 proposes a prompt group and an unprompted group, then removes the prompt and changes the second platform’s height. B114 proposes practice checkpoints that preserve approach speed and resources, then a full run without checkpoints. Both record a plan and no result.
- **O14, existing inference.** The note for W17 and W13 in `war-stories.md` states that the same missed jump can be an input problem, a late view of the landing or a poor choice under pressure. It is labelled a design inference there and stays one here.

**Absent from the catalog.** No row describes an adaptive difficulty system, an assist option, a practice mode or a slow motion setting in any credited game. Every statement about those features in this study is a hypothesis. `practice-through-failure` cites the osu! no-fail implementation by file and method. `stagger-catch-up` cites a specific SuperTuxKart revision. This pass did not inspect either implementation again.

## 4. Design hypotheses

These are proposals. None has been tested.

- **H1.** Help has taught something when the player can state the rule and apply it at a moved landing with the help removed. A clear under help cannot show that.
- **H2.** A declared offer that the player may decline produces more unassisted successes at the moved landing than silent scaling. The proposed mechanism is attribution. A player who knows the platform was slowed will not credit the clear to an unrelated change in their own input.
- **H3.** Help should end on a demonstration, such as two assisted landings. A timer or an attempt count ends help without evidence that the rule was used.
- **H4.** Optional rehearsal improves execution on the unchanged final test. It can also teach a sequence. The moved landing separates the two outcomes.
- **H5.** A slowed approach changes the interval the player practises. One rehearsal at full tempo before the final test restores the tested interval.
- **H6.** A room that combines two familiar rules asks for a new decision. A room that raises speed or health asks for the same decision with less margin.
- **H7.** A stronger build can stand in for a learned rule. A room that sets health and damage to fixed values separates the two.
- **H8.** Help comes in three kinds: input tolerance, earlier information and reduced demand. Only reduced demand needs to be withdrawn. This extends O14.

## 5. Playable comparisons

Each comparison changes one rule. Timing and count values are untested starting values chosen for the first build.

**Shared rules.** The avatar can run, jump and dash once in the air. Landing on any solid surface restores the dash. A teaching room places a low platform inside a gap the dash alone cannot cross. The final test is a longer gap with a moving platform at its midpoint. The transfer test uses the same rule with the platform at a different height and distance.

| ID | Rule changed | Held fixed | Player may choose | Recorded |
| --- | --- | --- | --- | --- |
| P1 | Kind of help in rooms 1 to 4: none, a practice checkpoint before the landing, or a platform slowed to 60 percent after three consecutive misses | Avatar physics, room geometry, restart time, final test, transfer test | Whether to rehearse, whether to accept the slower approach, when to retry | First unassisted success on the final test and on the transfer test, chosen retries, the explanation of the rule |
| P2 | Whether the slower approach is declared or applied silently | Trigger, slow factor, withdrawal after two assisted landings | Whether to accept, in the declared version only | The same measures as P1, plus what the player believes changed |
| P3 | Practice tempo: slow only, slow then one full-speed rehearsal, or full speed only | Passage, sound cue, final test | Number of rehearsals | Signed input offset at the transition, chosen retries, first unassisted pass |
| P4 | How a third room escalates: faster projectiles, more enemy health, or a parry required while crossing a gap | Two teaching rooms, exit test | Order of actions inside the room | First unassisted exit, chosen retries, the rule named after a miss |
| P5a | Whether a gate room sets health and damage to fixed values | Run layout, upgrade pool, gate hazard position | Which route to take, what to change after a failure | Route chosen, stated plan, gate result with upgrades removed at the unchanged hazard |
| P5b | Whether one gate hazard moves after upgrades are removed | Upgrades removed, run layout, gate rule | Which route to take, what to change after a failure | Route chosen, stated plan, gate result at the moved hazard compared with P5a |

**Measures.** First unassisted success is the attempt number of the first clear with no help active. A chosen retry is one the player starts voluntarily, counted apart from forced restarts and from rehearsals. The explanation is collected twice. Before the transfer test the player predicts what will restore the dash. After it the player says what did. Time to clear rooms 1 to 4 is logged and excluded from any claim about transfer.

**Reporting.** A report follows `CONTRIBUTING.md`. It states the question before the result, gives the number of attempts and the input settings, and keeps observations apart from explanations.

## 6. Counterexample

The recommendation breaks down or reverses in these cases.

- **X1, input tolerance.** The grace period in O7 protects a jump the player already intended. It can stay silent and permanent. Declaring it or withdrawing it would add a timing boundary the player was never meant to learn. This reverses H2 and H3 for that kind of help.
- **X2, a removed failure condition.** In O9 the team removed one failure condition and kept the sensory effects. Keeping that test identical would have preserved the difficulty problem the team reported. The recommendation assumes the final test is worth passing.
- **X3, a layout that changes every attempt.** In O5 the next layout changes while the rules stay. If every attempt changes the landing, the transfer check is already part of normal play. A fixed final test would need a separate implementation.
- **X4, players below the unassisted threshold.** A player who cannot meet the full-speed window gains nothing when help is withdrawn. The catalog records no such case, so this boundary is a hypothesis. The danger line of `rehearse-at-real-tempo` keeps a lasting speed setting for it.
- **X5, discovery as the test.** The focus strings for G191 and G087 concern finding or recognising a rule. An offer that names the rule would remove the task being tested.

## 7. Falsifying observation

Each observation would weaken the recommendation if a run produced it.

- **F1.** Players given silent scaling reach the first unassisted success at the moved landing in as few attempts as players given a declared offer, and explain the rule as accurately. This weakens H2.
- **F2.** Players who decline the declared offer stop playing more often than players under silent scaling. The offer then carries a cost that the recommendation ignores.
- **F3.** Players in the fixed curve arm match the rehearsal and slower approach arms on the transfer test. Help of either kind then adds nothing measurable, and the fixed curve is the cheaper design.
- **F4.** Players who explain the rule correctly do no better at the moved landing than players who cannot. The explanation is then a poor measure of mastery, and H1 needs a different criterion.
- **F5.** Slow practice alone yields the same input offsets at full speed as slow practice followed by a full-speed rehearsal. This weakens H5.
- **F6.** The combined room in P4 draws the same explanations and retries as the faster and tougher rooms. This weakens H6.

## 8. Linked corpus entries

**New designs, all `unaudited`.**

- [B115](../../designs.md#b115), Withdraw help once the player shows the rule.
- [B116](../../designs.md#b116), Combine two familiar rules before raising speed.
- [B117](../../designs.md#b117), Keep one test a stronger build cannot pass alone.

**New troubleshooting slugs in [problems.jsonl](../../problems.jsonl), all `unaudited`.**

- `disclose-adaptive-scaling`, Tell players when a test has been made easier.
- `rehearse-at-real-tempo`, Finish slowed practice at the real tempo.
- `combine-lessons-before-the-test`, Let players combine two lessons before the first real test.

**Anchor entries, both `unaudited`.**

- [B107](../../designs.md#b107), Teach the rule before naming the move.
- [B114](../../designs.md#b114), Let players rehearse one difficult transition.

**Related existing entries and the difference.**

- [B012](../../designs.md#b012) isolates a technique with a visible opponent. B115 adds a withdrawal rule.
- [B108](../../designs.md#b108) grades hints for a deduction. B115 grades help for an execution rule.
- `practice-through-failure` lets practice continue past a failure. `rehearse-at-real-tempo` concerns the speed of that practice.
- `forgive-late-takeoff` is the input tolerance in X1.
- `separate-fear-from-failure` is the removed failure condition in X2.
- `prototype-the-decision` tests a combined encounter with testers. `combine-lessons-before-the-test` places one in onboarding for players.
- `blind-first-objective` supplies the uncoached first attempt that P1 depends on.

## 9. Unrun tests

P1, P2, P3, P4, P5a and P5b have not been built or run. The observe lines of B115, B116 and B117 and the verify lines of the three new slugs describe the same unrun tests. No result, count or player quote exists for any of them.
