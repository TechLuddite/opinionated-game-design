# R2. Which cues let a player act in time?

**Working recommendation, untested.** Signal an incoming strike by sound, motion and vibration with the same lead time, measured where the player receives each signal. Give every channel its own switch and strength setting. Judge a cue by timing error against contact and by reported comfort. Judge impact feedback separately by how heavy the hit feels.

Roadmap entry [R2](../roadmap.md#r2), research area *Sound, haptics and game feel*. Drafted on 2026-12-17 for `research/studies/r2-sound-haptics-feel.md`.

## 1. Research question and scope

**Question.** Which cues let a player act in time? The pass starts from [B049](../../designs.md#b049) and [B110](../../designs.md#b110). It compares one incoming strike signalled by sound, by motion or by vibration with the same lead time, alone and in combination.

**Status.** Every corpus entry linked from this study, new or existing, has `audit_status` set to `unaudited`. **No playtests have been run.** No game was replayed, no footage was reviewed and no interview was reread for this pass. The study relies on the catalog rows as they stood on 2026-12-17.

**In scope.** The study covers a single timed response to one strike, the feedback that follows a landed hit and a slow change of state reported by a continuous signal.

**Out of scope.** The study excludes music composition, spatial audio rendering and controller hardware design. Grading of rhythm inputs is covered by `symmetric-hit-windows`. Captions for unseen threats are covered by B110.

**Evidence classes.** A credit in `games.csv` is a source fact about a release. The study focus beside it is an editorial proposal. A comparison in `mechanics.md` is an original hypothesis with a chapter locator. An interview row in `war-stories.csv` paraphrases what a developer reported. None of these is a playtest.

**Limit of the catalog.** No game row, mention, comparison or interview in the catalog records a vibration rule, a freeze on impact, a camera shake or an output delay. Every statement about those in this study is a hypothesis.

## 2. Referenced games, comparisons and interviews

### Credited games

Titles, years and platforms are the credited values in [games.csv](../genre-atlas/games.csv). The focus column is verbatim.

| ID | Credited title | Year | Platform | Study focus | Use here |
| --- | --- | --- | --- | --- | --- |
| G007 | Onimusha: Warlords | 2001 | PlayStation 2 | time a counter at contact | B118, two new slugs |
| G149 | PaRappa the Rapper | 1996 | PlayStation | repeat and vary a phrase | B049 |
| G163 | Geometry Dash | 2013 | PC | learn a fixed obstacle sequence by ear | B049, B118 |
| G209 | Bayonetta | 2009 | PC | convert a late dodge into slowed time | B118, B119, `clear-feedback-before-next-threat` |
| G230 | Cuphead | 2017 | PC | learn boss phases and parry selected attacks | D05, `distinguish-blocked-from-landed` |
| G265 | DOOM: The Dark Ages | 2025 | PC | parry an incoming projectile | B118, `clear-feedback-before-next-threat` |
| G273 | Beatmania | 1997 | Arcade | coordinate keys with a turntable | `align-cue-channels` |
| G274 | Dance Dance Revolution | 1998 | Arcade | transfer weight between arrows | D08, counterexample X1 |
| G276 | Guitar Hero | 2005 | PlayStation 2 | maintain a phrase to build a multiplier | B049 |
| G278 | Sayonara Wild Hearts | 2019 | PC | follow a changing musical route | B120 |
| G279 | Metal: Hellsinger | 2022 | PC | time fire to raise damage | B049, D08, B119 |
| G280 | Hi-Fi Rush | 2023 | Xbox Series X | land attacks on the beat | B049, D08, B119, `align-cue-channels` |
| G399 | Diablo | 1996 | PC | weigh deeper loot against the return trip | Atlas match for W05 |
| G415 | Myst: Masterpiece Edition | 1999 | PC | infer a machine’s operation from the environment | B120, version match for W14 |
| G426 | Otogirisou | 1992 | Super Famicom | choose a branch through a changing horror story | Genre label record O11 only |
| G454 | Ecco the Dolphin | 1992 | Mega Drive | use sonar to read a submerged route | B120 |
| G457 | Metal Gear Solid | 1998 | PlayStation | read patrols and evade pursuit | B110 |
| G498 | Crypt of the NecroDancer | 2015 | PC | commit to one dungeon action per beat | B049, D08, `align-cue-channels` |
| G499 | 3D Monster Maze | 1982 | ZX Spectrum | infer an unseen pursuer’s distance | B110, B120 |
| G506 | Dead Space | 2023 | PC | target limbs to interrupt pursuit | B119, `distinguish-blocked-from-landed`, version match for W26 |
| G507 | Amnesia: The Dark Descent | 2010 | PC | break sight without fighting | B110, D19, atlas match for W22 |

**Version notes.** The catalog records a credited year and platform and no build, patch or revision number. This study adds none. G506 is the 2023 PC credit. The notes in `war-stories.md` state that G506 is the remake and that W26 concerns the original. G415 is the 1999 *Masterpiece Edition*, and the register marks W14 as a version match. The row for G499 does not say which channel carries the distance cue.

### Comparisons

Locators are the chapter starts recorded in [mechanics.md](../genre-atlas/mechanics.md).

| ID | Title | Locator | Games named in the cue |
| --- | --- | --- | --- |
| D04 | Decide who controls exposure | C04 at 00:09:20 and C15 at 00:49:21 | G039, G252, G266, G267 |
| D05 | Let players read the escape route | C07 at 00:20:07, C08 at 00:25:18, C13 at 00:44:04 and C14 at 00:46:23 | G005, G236, G107, G230 |
| D08 | Decide which action owns the beat | C16 at 00:54:24 and C37 at 02:01:23 | G274, G498, G279, G280 |
| D09 | Choose where the uncertainty belongs | C18 at 00:58:46 and C19 at 01:02:46 | G281, G315, G316, G317 |
| D14 | Attach growth to a decision the player still makes | C26 at 01:22:02 through C28 at 01:25:41 and C38 at 02:05:38 | G379, G386, G400, G396, G531 |
| D16 | Let the player bring the key back in their head | C09 at 00:27:04, C33 at 01:42:10 and C35 at 01:53:19 | G164, G497, G488, G559 |
| D19 | Change what death costs | C36 at 01:57:43 and C37 at 02:01:23 | G504, G507, G550, G516, G518 |

The hypotheses below draw on D08, D05 and D19. D04, D09, D14 and D16 appear because the register links W26, W32, W05 and W14 to them.

### Interviews

Archive dates and cues are the values in [war-stories.csv](../genre-atlas/war-stories.csv).

| ID | Subject | Archive date | Interview cue | Related comparison | Atlas match |
| --- | --- | --- | --- | --- | --- |
| W05 | Diablo | August 18, 2020 | First real-time skeleton encounter | D14 | G399 |
| W14 | Myst | January 28, 2020 | Button, door and generator sounds | D16 | version G415 |
| W22 | Amnesia: The Dark Descent | April 16, 2019 | Low sanity and failure conditions | D19 | G507 |
| W26 | Dead Space | January 8, 2019 | Drag tentacle sequence | D04 | version G506 |
| W32 | Thief: The Dark Project | February 20, 2018 | Guard suspicion and spatial sound | D05 D09 | new |

### Narrated mentions

These rows in [mentions.csv](../genre-atlas/mentions.csv) locate a name in the captions. They record no rule, so none is used as evidence below.

| ID | Name | Reference type | Chapter | Caption cue |
| --- | --- | --- | --- | --- |
| N076 | Beat Saber | title reference | C16 | 00:56:18 |
| N077 | Thumper | title reference | C16 | 00:56:18 |
| N216 | Silent Hill | title reference | C36 | 01:59:02 |
| N218 | Fatal Frame | title reference | C36 | 01:59:02 |

## 3. Observed rules

Each line restates a catalog record and names its evidence class. Recorded means present in the catalog. This pass verified none of the records independently.

- **O1, comparison D08.** In a dance chart the beat is the answer. In NecroDancer the beat is also the enemy’s turn. Metal: Hellsinger rewards synchronised fire and lets the player keep navigating between shots. Hi-Fi Rush coordinates a wider scene around the beat so an environmental cue can help recover timing after a miss.
- **O2, comparison D08.** The proposed test for D08 asks for visual cues and a calibrated audio offset. It is recorded as unrun.
- **O3, comparison D05.** A dense bullet pattern works when movement can be planned through a stable gap. Cuphead gives particular projectiles extra value by letting a player deliberately parry them. The proposed test counts unreadable deaths separately from execution errors.
- **O4, comparison D19.** A game that removes fighting can make listening and hiding central.
- **O5, interview W32.** Graduated suspicion and audible clues gave the player time to interpret a guard’s reaction and respond.
- **O6, interview W14.** Distinct sounds communicated that an action had affected a mechanism even when its full consequence lay elsewhere.
- **O7, interview W22.** A hard consequence for low sanity created difficulty problems. The team retained sensory effects while removing that specific failure condition.
- **O8, interview W05.** The real-time experiment connected a click to the character approaching and striking a target.
- **O9, interview W26.** The team retained aiming and firing while the player was dragged through a scripted event.
- **O10, study focus.** The focus strings for G007, G209, G230 and G265 each name a timed response to an incoming attack. The string for G163 names learning by ear. The string for G454 names sonar.
- **O11, genre label.** `genres.csv` gives the tag `sound` the label Sound novel, study chapter C30 and the player decision “Use sound and prose to anticipate a consequence”. Its only credited game is G426.
- **O12, existing designs.** B049 proposes muting a demonstration after two cycles. B110 proposes captions that carry the same coarse direction and change in distance as the sound, with identity and exact position unknown in both channels. Both record a plan and no result.
- **O13, existing troubleshooting.** `redundant-danger-cues` asks for a warning that stays readable without colour or sound. `recover-the-beat` asks for an independent visual pulse aligned with the calibrated beat. `separate-feel-from-state` asks a player to classify a hit, a miss and an immune target from a capture. This pass did not inspect their references again.

## 4. Design hypotheses

These are proposals. None has been tested.

- **H1.** Lead time is equal only when physical cue onset is measured at the speaker, the screen and the controller against a common clock. Signals that start together in the game arrive apart, because each output path adds its own delay. Player tapping measures combined output, perception, anticipation and input delay, so it calibrates response offset separately from hardware onset.
- **H2.** A player commits on one channel and uses the others to confirm. A pair of aligned cues should produce a timing error no larger than the better cue alone.
- **H3.** The strike must stay answerable in time with any single channel switched off. Independent switches and strength settings make that condition testable for each player.
- **H4.** Perceived impact and timing accuracy are separate measures. Freeze, shake and rumble can raise the first and worsen the second.
- **H5.** A freeze of the whole scene leaves the next strike’s lead time intact in play time. A freeze of only the two fighters in contact spends part of the player’s response time while the next strike keeps moving.
- **H6.** The response to a hit should be chosen after the outcome is known. Damage, a block, a miss and an immune target then each get a response the player can tell apart on one channel.
- **H7.** A discrete strike suits a signal with a clear onset. A state that changes by degrees suits a continuous signal. This extends O5.
- **H8.** Comfort can fail before timing does. A sustained vibration or a strong shake may become unpleasant while timing error is still unchanged, so comfort has to be asked about directly.
- **H9.** Where doubt is the intended experience, the channels should carry equal uncertainty instead of equal precision. This extends B110 and O7.

Which single channel gives the smallest timing error is an open question for P1. This study makes no prediction about it.

## 5. Playable comparisons

Each comparison changes one rule. Timing values are untested starting values chosen for the first build.

**Shared rules.** One enemy raises an overhead strike with a wind-up of 800 milliseconds. A block counts when the press falls within 100 milliseconds either side of contact. The gap between strikes varies from 2 to 5 seconds, so the previous strike cannot act as a cue. The sound cue is a tone that rises until contact. The motion cue is the raised arm. The vibration cue is a ramp that peaks at contact.

| ID | Rule changed | Held fixed | Player may choose | Recorded |
| --- | --- | --- | --- | --- |
| P1 | Which channels signal the strike: each alone, each pair, all three | Wind-up, block window, clock-measured physical onset lead time for each channel, enemy, input device | In a final block, the mix and strength of channels | Signed timing error, reported moment of commitment, signal named, comfort, weight of the hit |
| P2 | Whether each channel uses uncalibrated defaults or per-channel tapping calibration | Strike, clock-measured onset, block window | Nothing in the uncalibrated version | Mean signed error for each channel before and after calibration, repeated on a second output device |
| P3 | Freeze on a landed heavy attack: none, whole scene, or the two fighters in contact | Hit timing, shake and rumble length, lead time of a second enemy’s strike that begins during the feedback | Whether to continue the attack or answer the second strike | Weight rating of the first hit, timing error on the answer to the second strike |
| P4 | Whether damage, a block, a miss and an immune target share one response or have four | Enemy, attack, health values, one channel active at a time | Next action after each outcome | Outcome named by the player, next action, attacks continued into a guard, comparison with the event log |
| P5 | How rising pressure is reported: a hum that climbs in pitch, a slow controller pulse, or a wall gauge | Pressure curve, one step change when a valve fails, room layout | Level and off switch for each channel, when to look at the gauge | Delay before the player calls the failure, signal named, glances at the gauge, comfort over the session |

**Measures.** Physical cue onset for P1 is verified against a common clock using a microphone, light sensor and vibration sensor before testing. Signed timing error is the press time minus the contact time. The moment of commitment is marked by the player on a replay of the strike after each block. Comfort is a rating after each block, an open question and a note of any channel the player lowered or switched off. The weight of the hit is rated on its own scale and is never merged with timing into one score.

**Participants.** The comparisons should include deaf and hard of hearing players, as B110 does, players who normally play muted and players whose device has no vibration. Any participant may switch vibration off or stop at any point.

**Reporting.** A report follows `CONTRIBUTING.md`. It states the question before the result, gives the number of attempts, the output devices and the input settings, and keeps observations apart from explanations.

## 6. Counterexample

The recommendation breaks down or reverses in these cases.

- **X1, the beat is the answer.** In O1 a dance chart makes the beat the answer, and the focus string for G163 concerns learning by ear. A visual cue with equal lead time would change the skill being tested. It still has a place in recovery, as `recover-the-beat` proposes. The recommendation holds for a warning and fails as a claim that channels are interchangeable for the skill.
- **X2, doubt as the experience.** O4 describes a game where listening and hiding are central. O7 describes sensory effects that were kept after a failure condition was removed. A precise, redundant warning would remove the doubt. H9 applies there in place of H1.
- **X3, a state that changes by degrees.** O5 describes suspicion that builds. A single lead time has no meaning for it. P5 and B120 cover that case, and P1 does not.
- **X4, a finishing blow.** When no further threat can start, a long freeze and a strong rumble mask nothing. Shortening them would lower the weight of the hit for no gain. This reverses B119.
- **X5, a deliberately disguised outcome.** A hidden weak point may depend on a block and a damaging hit sounding alike until the player finds the difference. This reverses H6.

## 7. Falsifying observation

Each observation would weaken the recommendation if a run produced it.

- **F1.** Timing error and its spread are the same for every channel at equal measured lead time, and players cannot say which signal they used. Channel choice then has no effect on acting in time, and independent controls become a comfort feature only.
- **F2.** A pair of aligned cues gives a larger timing error than the better cue alone. This weakens H2 and the advice to offer combinations.
- **F3.** Calibration leaves the signed error for each channel unchanged across output devices. The proposed tapping calibration method then fails to compensate for perceived or path delay, which weakens that part of H1 and `align-cue-channels`.
- **F4.** Removing the freeze, the shake or the rumble lowers the weight rating and leaves timing error on the second strike unchanged. The feedback was then masking nothing, which weakens H4, H5 and B119.
- **F5.** Players name blocked and damaging hits correctly when both share one response. Another signal already carries the outcome, which weakens H6.
- **F6.** Players report discomfort and still leave every channel at its default. Independent controls alone do not secure comfort, and the default levels need study first.
- **F7.** The hum and the pulse in P5 give no shorter delay than the gauge and lower comfort ratings. This weakens H7 and B120.

## 8. Linked corpus entries

**New designs, all `unaudited`.**

- [B118](../../designs.md#b118), Give one strike the same warning in each channel.
- [B119](../../designs.md#b119), Keep the next decision readable through a heavy hit.
- [B120](../../designs.md#b120), Let a continuous signal report a slow change.

**New troubleshooting slugs in [problems.jsonl](../../problems.jsonl), all `unaudited`.**

- `align-cue-channels`, Measure each warning where the player receives it.
- `clear-feedback-before-next-threat`, End impact feedback before the next warning starts.
- `distinguish-blocked-from-landed`, Give a blocked hit a different response from a damaging one.

**Anchor entries, both `unaudited`.**

- [B049](../../designs.md#b049), Let the player choose what to put on the beat.
- [B110](../../designs.md#b110), Use captions to communicate uncertainty.

**Related existing entries and the difference.**

- [B005](../../designs.md#b005) rewards a counter at contact. B118 compares the channels that signal the moment.
- [B089](../../designs.md#b089) delays the final effect of a heavy hit to leave room for an action. B119 concerns feedback that hides the next warning.
- [B101](../../designs.md#b101) prices a better view. B120 reports a slow change without a view.
- `redundant-danger-cues` makes a warning readable without colour or sound. `align-cue-channels` concerns when each channel arrives.
- `separate-feel-from-state` is a test method for perceptible outcomes. `distinguish-blocked-from-landed` names one cause, a response chosen before the outcome is known.
- `confirm-remote-switch` and `allow-suspicion-to-subside` already draw on W14 and W32.

## 9. Unrun tests

P1, P2, P3, P4 and P5 have not been built or run. The observe lines of B118, B119 and B120 and the verify lines of the three new slugs describe the same unrun tests. No result, measurement or player quote exists for any of them.
