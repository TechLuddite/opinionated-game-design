# R5. Sports, tabletop and educational games

## Research question and scope

**Which lessons survive a change of format?** Test whether players can predict which gate a defender will leave when the formation changes and the coaching arrow disappears. Record the prediction before anybody moves. Score the throw independently.

All entries are `unaudited`. No playtests have been run. The lesson concerns a rule for covering space. A separate comparison examines how players interpret a rebound and a tied arrival.

## Referenced games, comparisons and interviews

[games.csv](../genre-atlas/games.csv) supplies the credited year, platform and study focus for each release. No additional build or patch version is assumed.

| ID | Credited release | Year | Platform | Study focus |
| --- | --- | --- | --- | --- |
| G047 | Pong | 1972 | Arcade | redirect a return with paddle contact |
| G053 | NBA Jam | 1993 | Arcade | build a streak for a power surge |
| G055 | NBA Street Homecourt | 2007 | Xbox 360 | build a scoring opportunity with tricks |
| G058 | Breakout | 1976 | Arcade | open a channel above the wall |
| G284 | Codebreaker | 1978 | Atari 2600 | eliminate codes using partial feedback |
| G303 | Backgammon | 1979 | Atari 2600 | weigh racing against blocking |
| G305 | Video Chess | 1979 | Atari 2600 | exchange pieces for position |
| G311 | Sid Meier’s Civilization | 1991 | DOS | convert exploration into settlement decisions |
| G315 | XCOM: Enemy Unknown | 2012 | PC | reserve a reaction shot instead of advancing |
| G316 | Into the Breach | 2018 | PC | redirect a declared attack |
| G474 | Peggle | 2007 | PC | predict a bounce with limited shots |
| G494 | Chants of Sennaar | 2023 | PC | infer a glyph from repeated contexts |
| G523 | Slay the Spire | 2019 | PC | balance immediate defence against future draws |

[Caption references](../genre-atlas/mentions.csv) locate N026 FIFA at C05, 00:13:12, N087 Chess at C19, 01:02:59 and N124 The Sumerian Game at C21, 01:12:12. In [genres.csv](../genre-atlas/genres.csv), `soccer` (Association football, C05, "Create passing angles away from the ball") lists N026 and N027, and `education` (Educational, C43, "Apply a learned idea in a new situation") has a blank game list. The catalog credits no association football or educational game. These are mentions and genre labels. The passing exercise below is an original proposal.

## Observed rules

The following descriptions come from the [atlas comparisons](../genre-atlas/mechanics.md). The chapter times locate discussions. The atlas classifications and tests have not been human reviewed.

- **D03. Change who sends the ball back** (C05 at 00:10:46 through C07 at 00:20:07). A return in Pong makes the opponent move. In Breakout a return can open a channel through the wall.
- **D09. Choose where the uncertainty belongs** (C18 at 00:58:46 and C19 at 01:02:46). Into the Breach displays attacks before they resolve. In XCOM: Enemy Unknown a shot can miss.
- **D11. Move the decision earlier when removing direct control** (C19 at 01:02:46 and C20 at 01:07:17). Civilization gives time to compare investments. In an auto battler, purchases and positioning precede combat.
- **D17. Make a deduction survive a lucky guess** (C30 at 01:34:24, C35 at 01:53:19 and C43 at 02:13:40). Chants of Sennaar puts a proposed translation to use in a second context.

The [interview register](../genre-atlas/war-stories.csv) records three changes in play or presentation.

- **W07. NBA Jam** (June 16, 2020, “Score disparity and hot streaks”). A streak changed which attempts were safe for the opponent. A quick reply could end it.
- **W16. Sid Meier’s Civilization** (September 23, 2019, “Zoning prototype and individual units”). The zoning prototype left long periods of observation. Turns allowed deliberate orders across a growing empire.
- **W21. Slay the Spire** (May 2, 2019, “Enemy selection and persistent intent icons”). The team tried hidden moves, descriptions on selection and simultaneous forecasts above enemies.

B024 compares spending an advantage now with extending it. B063 asks which observation rules out alternatives.

## Design hypotheses

**B127.** Use the next possession from B024 to separate choosing a response from making the pass. A player may identify the right opening and still miss the release. If release timing accounts for the misses, automatic delivery should rescue passes aimed at the predicted opening. It cannot rescue a pass aimed at a covered gate.

**B128.** Apply B063 by asking which defender has the shorter route before showing the answer. Players may use that same test in a new format. Reverse the shorter route while the empty gate stays put to test whether players repeat a familiar target.

**B129.** If the rebound diagram and the printed odds describe the same six contacts, players should be able to name the scoring contacts and explain who wins a tie in either format.

## Playable comparisons

### B127. One position, three ways to pass

Mark three gates, left, middle and right, two squares apart on one line. Put a receiver beyond each gate. Two guards start in different gate columns. Each covers its own column regardless of depth. A decoy runs to the unguarded gate on the first beat. The guard with the shorter route to that gate switches to it. The other stays. Only the vacated column is open on the second beat.

Count horizontal squares plus depth behind the line. No diagonal steps count. The switch always finishes in one beat, regardless of distance. Use positions without equal distances. Set up the following cards. Keep the last two columns on the referee’s copy.

| Card | Left depth | Middle depth | Right depth | Distances to empty gate | Open on beat two |
| --- | --- | --- | --- | --- | --- |
| P1, practice | 0 | 1 | empty | Left 4, middle 3 | Middle |
| P2, practice | empty | 3 | 0 | Middle 5, right 4 | Right |
| T1, transfer | 1 | empty | 3 | Left 3, right 5 | Left |
| T2, transfer | 1 | empty | 0 | Left 3, right 2 | Right |

Before the decoy, ball or any piece moves, ask “Where will space open?” Record a single gate privately. Then ask the player to commit to a pass target. Permit a different target and retain both answers. Give no correction between them.

1. **Sports drill.** Mark the gates with cones. On the first beat move the guard marker. On the second, roll a soft ball through a gate. A release counts from the start of beat two until beat three begins. Record release time and the gate crossed even on a blocked pass. Use markers for guards so nobody has to stand in the path.
2. **Tabletop turn.** Lay a target card face down. Move the nearer guard, reveal the card and move the ball token through the named gate. Check for a block after the move. There is no speed requirement.
3. **Teaching puzzle.** Give the player a grid and two guard pieces. After the forecast and target, ask them to move the covering guard and draw the pass. Check the guard move against the distance rule. Resolve the drawn pass against the correct position even if the player moved the wrong piece.

Keep three scores per attempt. **Prediction** earns one for naming the gate the rule opens. **Execution** earns one for sending the ball to the declared target within the permitted window, even if guarded. **Completion** earns one for an on-time pass through the actual opening. A wrong forecast followed by a corrected target can score zero, one, one. A correct forecast followed by a late throw can score one, zero, zero. Record an omitted answer separately and include it in the attempt count.

In the drill, randomly assign manual or automatic delivery after both declarations. For automatic delivery, put the ball at the declared gate on beat two. Keep the guard rule fixed. Compare missed releases and wrong gates for correct forecasts. In tabletop play, automatic placement leaves no motor test. Report execution by format and keep the puzzle’s guard-placement errors separate.

### B128. Transfer without the coaching arrow

Use a fresh group for this comparison. Teach the distance rule with P1, P2 and their left-right reflections. In one group show the correct pass arrow before each practice forecast. In another show it only after the forecast. Ask both groups which guard has the shorter route before each practice forecast. Match the positions, practice count and explanation. Retain readable gate labels and equivalent spoken positions in both groups.

Assign each player one practice format and one test format. Include each direction between formats and a group that stays in each original format. Give a separate group the same rule and controls without practice. For the test, change to T1 or T2, remove all arrows, suggested moves and corrective prompts, and alternate which card appears first. Use the same neutral forecast question. Collect both cards’ forecasts and targets before revealing either outcome.

Compare correct first forecasts over all first attempts by training condition and format pair. Compare with the same-format group to estimate the cost of switching and with the group without practice to estimate the value of rehearsal. Also count players correct on both cards. Only the right guard moves closer between T1 and T2. Ask which distance changed after both commitments. Record explanations separately from the score.

For a prompt check, give a separate matched group the same changed formation in the original format with the arrow still present. Compare with the original-format group without arrows. Keep assisted answers out of the transfer score. Record attempt counts, beat length, input method and any access settings with each comparison.

### B129. What happens when the ball and guard arrive together?

Use a separate final possession. Give the team one advantage token from a streak, as a variation on B024. Spend it on a direct pass for one certain point or stake it on a bank pass. A bank pass scores two if it beats the guard and zero otherwise. A tied score leads to overtime. A lead wins and a deficit loses after the possession. Try a level score and a one-point deficit. At a level score the direct pass wins outright, so a bank choice there indicates a misread rule. Count those choices separately. Ask which pass the player wants before drawing a contact.

Draw six equal contact zones on a rebound board. For each, mark a path with one square per beat. Paths 1, 2 and 3 reach the gate in two beats, path 4 in three, and paths 5 and 6 in four. The guard arrives on beat three and wins ties. Draw one of six equally likely numbered tokens and move the ball along the corresponding path. Replace the token after each play.

Compare the diagram with a tabletop card listing the same arrival beats and tie rule. Keep the draw sequence and score situations matched. Before each draw, ask which contacts score and who takes contact 4. Three of six contacts score under the proposed rule. Log the forecast, pass choice, draw and result separately. Replay all six contacts with the ball and guard updates in both orders. A different winner on contact 4 indicates a resolution discrepancy that must be fixed before comparing understanding.

## Counterexample

A live defender who watches the passer can feint and recover after the passer commits. A static shortest-route prediction can then be wrong even when the player recognises the feint in time. If the lesson is to react to that recovery, let players redirect the pass and score the correction after the defender moves. Locking the pass early would remove the skill under study.

## Falsifying observation

Weaken the transfer claim if trained players improve on new positions in their original format but match the group without practice on first forecasts after a switch. Repeating the same answer across T1 and T2 despite correct guided play would also count against the proposed lesson. If automatic delivery improves completions alone, credit execution. If players disagree about contact 4 despite identical replay outcomes, revise the explanation of ties.

## Linked corpus entries

Starting entries are [B024 · Turn a streak into a spending decision](../../designs.md#b024) and [B063 · Make a question valuable even when the guess is wrong](../../designs.md#b063).

| Proposed design | Troubleshooting slug in the corpus |
| --- | --- |
| [B127 · Score the opening before the pass](../../designs.md#b127) | [`separate-pass-errors`](../../problems.jsonl) |
| [B128 · Test a passing rule in a different format](../../designs.md#b128) | [`test-passing-without-arrows`](../../problems.jsonl) |
| [B129 · Explain a risky pass before the draw](../../designs.md#b129) | [`settle-simultaneous-interceptions`](../../problems.jsonl) |

**Related existing entries and the difference.**

- [B107](../../designs.md#b107) and [B115](../../designs.md#b115) test transfer after removing a prompt or assist at a moved landing in the same game. B128 tests transfer of a spatial rule across sports, tabletop and puzzle formats.
- `interrupt-scoring-streak` uses W07 to let a trailing side break a streak. `separate-pass-errors` separates a bad lane forecast from a mistimed throw.
- `blind-first-objective` tests an uncoached first objective, and `compare-enemy-intents` draws on W21 for simultaneous threat previews. `test-passing-without-arrows` checks whether a player followed a coaching arrow instead of comparing defender distances.
- `refresh-light-before-detection` checks order-of-update bugs in stealth visibility. `settle-simultaneous-interceptions` checks tie and callback order between board rules and animated replay.
