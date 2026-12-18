# R3. How can teammates help without taking control away?

**Working recommendation, untested.** Turn any ally action that moves another player’s character into an offer the recipient can accept, decline or ignore. Give the offer an expiry and a limit on repeats. Keep an automatic default for a teammate who cannot respond. Judge the rule by unwanted moves, repeated interruptions and time spent waiting, with accepted assists counted separately.

Roadmap entry [R3](../roadmap.md#r3), research area *Matchmaking, social dynamics and grief prevention*. Drafted on 2026-12-17 for `research/studies/r3-matchmaking-social-grief.md`.

## 1. Research question and scope

**Question.** How can teammates help without taking control away? The pass starts from [B046](../../designs.md#b046) and [B113](../../designs.md#b113). It compares similar and mixed experience pairs in a rescue, with an automatic pull and with an offer the recipient can decline.

**Status.** Every corpus entry linked from this study, new or existing, has `audit_status` set to `unaudited`. **No playtests have been run.** No game was replayed, no footage was reviewed and no interview was reread for this pass. The study relies on the catalog rows as they stood on 2026-12-17.

**In scope.** The study covers a rescue between two cooperating players, the jobs a newer partner can take, and shared supplies and doors that one player can use for everyone.

**Out of scope.** The study excludes rating systems, queue times, account sanctions, reporting tools and text or voice moderation. Opponents in a competitive mode are covered only as a boundary in section 6.

**Evidence classes.** A credit in `games.csv` is a source fact about a release. The study focus beside it is an editorial proposal. A comparison in `mechanics.md` is an original hypothesis with a chapter locator. An interview row in `war-stories.csv` paraphrases what a developer reported. None of these is a playtest.

**Limit of the catalog.** No game row, mention, comparison or interview in the catalog records a matchmaking system, an experience rating, a ready check, a removal vote or a consent prompt. Pair composition is the only matchmaking variable this study changes. Every statement about the other features is a hypothesis.

## 2. Referenced games, comparisons and interviews

### Credited games

Titles, years and platforms are the credited values in [games.csv](../genre-atlas/games.csv). The focus column is verbatim.

| ID | Credited title | Year | Platform | Study focus | Use here |
| --- | --- | --- | --- | --- | --- |
| G006 | Double Dragon | 1987 | Arcade | separate a crowd with throws | `let-allies-decline-displacement` |
| G034 | Forza Horizon 5 | 2021 | Xbox Series X | pick events across an open map | Series match for W04 |
| G040 | Operation Thunderbolt | 1988 | Arcade | divide aiming zones | B122 |
| G053 | NBA Jam | 1993 | Arcade | build a streak for a power surge | Atlas match for W07 |
| G138 | Mickey Mousecapade | 1987 | NES | keep two characters together | B046, B122, `bound-ready-checks-and-kick-votes` |
| G160 | Rayman Origins | 2011 | PC | coordinate rescues in motion | B046, B113, B121, `let-allies-decline-displacement` |
| G181 | Final Fight | 1989 | Arcade | use throws to clear space | D07 |
| G183 | The Simpsons Arcade Game | 1991 | Arcade | pair characters for team attacks | B046 |
| G190 | Teenage Mutant Ninja Turtles: Shredder’s Revenge | 2022 | PC | rescue a fallen teammate | B046, B113, B121, `place-late-joiners-safely` |
| G243 | Gauntlet | 1985 | Arcade | share food under constant attrition | B123, `place-late-joiners-safely` |
| G246 | Helldivers | 2015 | PC | share a screen under friendly fire | B046, B123, `bound-ready-checks-and-kick-votes` |
| G277 | Rock Band 3 | 2010 | Xbox 360 | rescue a struggling band member | B121, B122 |
| G293 | Tetris 99 | 2019 | Switch | redirect cleared lines toward rivals | Counterexample X4 |
| G404 | World of Warcraft | 2004 | PC | coordinate specialised party roles | B122, two new slugs |
| G539 | Infiniminer | 2009 | PC | excavate resources while opposing another team | B123, counterexample X4 |
| G546 | DayZ | 2018 | PC | judge whether another survivor is a threat | Counterexample X4 |
| G556 | Among Us | 2018 | PC | reconstruct movements from partial testimony | D22, counterexample X4 |
| G557 | Phasmophobia | 2020 | PC | share observations to identify a threat | D22 |
| G558 | PEAK | 2025 | PC | share limited supplies and recover a climbing partner | B113, D22, B121, B123, `let-allies-decline-displacement` |

**Version notes.** The catalog records a credited year and platform and no build, patch or revision number. This study adds none. The register marks W04 as a series match for G034, so the interview concerns the Forza series and the credit concerns one release. W33 matches the narrated mention N177 and has no credited game.

### Comparisons

Locators are the chapter starts recorded in [mechanics.md](../genre-atlas/mechanics.md).

| ID | Title | Locator | Games and mentions named in the cue |
| --- | --- | --- | --- |
| D01 | Give the player a reason to leave the best line | C02 at 00:03:53 | G019, G027, G025, G030 |
| D07 | Decide whether a crowd is a threat or a resource | C10 at 00:35:05 through C12 at 00:41:39 | G181, G192, G205, G208, N057 |
| D12 | Make a shortage traceable | C21 at 01:11:53 through C25 at 01:20:11 | G342, G348, G356, G367, G373 |
| D13 | Change what the player is responsible for | C23 at 01:18:07 and C41 at 02:11:21 | G365, G359, G552 |
| D22 | Design for the conversation the game should produce | C42 at 02:12:39 | G556, G557, G558 |

The hypotheses below draw on D22, D07 and D12. D01 and D13 appear because the register links W04, W07 and W19 to them.

### Interviews

Archive dates and cues are the values in [war-stories.csv](../genre-atlas/war-stories.csv).

| ID | Subject | Archive date | Interview cue | Related comparison | Atlas match |
| --- | --- | --- | --- | --- | --- |
| W04 | Forza series | September 13, 2020 | Contact limits on learned drivers | D01 | series G034 |
| W07 | NBA Jam | June 16, 2020 | Score disparity and hot streaks | D01 | G053 |
| W19 | This War of Mine | May 30, 2019 | Taking supplies from an elderly couple | D13 | new |
| W33 | Ultima Online | December 21, 2017 | Wildlife removal by simultaneous players | D12 | N177 |

### Narrated mentions

These rows in [mentions.csv](../genre-atlas/mentions.csv) locate a name in the captions. Apart from the genre label in O9, they record no rule and are not used as evidence below.

| ID | Name | Reference type | Chapter | Caption cue |
| --- | --- | --- | --- | --- |
| N110 | League of Legends | title reference | C20 | 01:10:26 |
| N111 | Dota 2 | title reference | C20 | 01:10:26 |
| N112 | Heroes of the Storm | title reference | C20 | 01:10:26 |
| N118 | Team Fortress | mod or mode | C20 | 01:10:49 |
| N177 | Ultima Online | title reference | C28 | 01:29:52 |
| N232 | Prop Hunt | mod or mode | C39 | 02:08:55 |
| N237 | Lethal Company | title reference | C42 | 02:13:31 |
| N238 | R.E.P.O. | title reference | C42 | 02:13:31 |

## 3. Observed rules

Each line restates a catalog record and names its evidence class. Recorded means present in the catalog. This pass verified none of the records independently.

- **O1, comparison D22.** PEAK gives friends unequal positions on a climb, so someone who has already succeeded can decide whether to spend supplies helping a stranded partner. Among Us gives people partial evidence and reasons to misrepresent it. Phasmophobia gives them partial evidence and a shared reason to reconcile it.
- **O2, comparison D22.** The proposed test counts voluntary questions, rescues and moments when one person has nothing useful to do. It keeps an accessible channel without voice in both versions. It is recorded as unrun.
- **O3, comparison D07.** A throw in Final Fight can turn bodies on both sides into one manageable group. The record concerns opponents and says nothing about throwing an ally.
- **O4, comparison D12.** Factorio lets the player follow a stalled belt back to the missing ingredient.
- **O5, interview W04.** The team limited contact copied from human driving because players disliked being on the receiving end.
- **O6, interview W07.** A scoring streak changed what the opponent could safely attempt. A quick reply could extinguish the streak.
- **O7, interview W19.** Supplies keep one group alive at another group’s expense. Survivors respond differently to the decision.
- **O8, interview W33.** Players depleted wildlife faster than the planned ecology could sustain, even after reward and replacement adjustments.
- **O9, genre label.** `genres.csv` gives the tag `friends` the label Social hangout co-op or friendslop, study chapter C42 and the player decision “Coordinate a simple task whose mishaps create conversation”. Its credited game is G558 and its mentions are N237 and N238.
- **O10, study focus.** The focus strings for G160, G190, G277 and G558 each name a rescue or recovery of a partner. G138 concerns keeping two characters together. G243 and G246 concern shared food and a shared screen respectively.
- **O11, existing designs.** B046 proposes a downed player who can mark a rescue point. B113 proposes a drop-in at a safe ledge, a visible request from the nearest teammate and a join that cannot consume the team’s last reserve. It lists unwanted rescues among its counts. Both record a plan and no result.
- **O12, existing troubleshooting.** `cancel-stale-vote` and `notify-each-resuming-player` cite open source revisions for a team vote and a resume prompt. `limit-imitation-contact` and `stress-shared-harvest` already draw on W04 and W33. This pass did not inspect their references again.

## 4. Design hypotheses

These are proposals. None has been tested.

- **H1.** An automatic pull moves a decision from the recipient to the helper. Unwanted moves will be most frequent in mixed experience pairs, where the experienced helper acts before the newer partner has chosen a route.
- **H2.** A declinable offer lowers unwanted moves and adds waiting. The waiting buys least in similar experience pairs, where the recipient would nearly always accept.
- **H3.** An offer with no limit on repeats becomes the interruption. An expiry and a short block after a decline bound it.
- **H4.** A teammate who cannot act cannot answer a prompt. That case needs an automatic default.
- **H5.** A newer partner contributes more when a job can only add to the team’s result. A job whose failure restarts everyone invites the stronger player to take it over.
- **H6.** A supply or door that any one player can use for all gives that player the whole team’s decision. Marked shares, a majority rule or a visible countdown bound the decision and add waiting.
- **H7.** Any step that needs every player’s confirmation gives each player a veto. Each veto needs a time limit and a default.
- **H8.** The dislike of being on the receiving end in O5 may extend from rivals to allies. This is an extrapolation from one interview about racing opponents.
- **H9.** A player who joins a session in progress needs a state they can recover from before they can accept or offer help.

## 5. Playable comparisons

Each comparison changes one rule. Timing values are untested starting values chosen for the first build.

**Shared rules.** Two players climb a wall. One player is stranded below a ledge with a slow route still open, so declining help is a real choice. The partner above holds a rope. In the automatic version the rope moves the lower player to the ledge at once. In the offer version the lower player sees a prompt and can accept, decline or ignore it. The offer expires after 5 seconds. A declined offer cannot be sent again for 10 seconds. A text and ping channel is available in every version.

**Pair composition.** An experienced player has cleared the room in an earlier session. A new player is on a first visit. A similar pair has two players of the same kind. A mixed pair has one of each. This stands in for what a matchmaker or a drop-in join would produce.

| ID | Rule changed | Held fixed | Player may choose | Recorded |
| --- | --- | --- | --- | --- |
| P1 | Automatic pull or declinable offer, run with similar pairs and with mixed pairs | Room, rope count, hazard timing, channel for messages | When to send the rope, whether to accept, which route to climb | Accepted assists, unwanted moves, repeated interruptions, time spent waiting |
| P2 | What happens to a fallen player who cannot respond: automatic recovery, or an offer that accepts itself on expiry | Fall trigger, recovery cost, room | When to recover the partner | Time until both players act again, recoveries the fallen player later calls unwanted |
| P3 | Whether a failed job restarts both players or only costs time | Crossing layout, three jobs, checkpoint | Which job to take, when to swap | Job picked by each player, takeovers by the stronger player, restarts caused by one player, waiting time |
| P4a | Crate allocation: free-for-all crate vs marked share per player with gifting allowed | Room, four players, single-click exit door rule | What to take, what to give | Items taken by each player, gifts offered, players left short |
| P4b | Exit door control: any player opens vs majority or visible countdown | Room, four players, marked crate shares | When to stand at the door, when to trigger countdown | Players left behind, waiting time at the door, voluntary exits |
| P5a | Late joiner timing: immediate join on request vs held until a safe point | Spawn position near leader, no spawn shield, encounter script, team supplies | When to confirm the join | Time to first voluntary action, defeats in the first 10 seconds |
| P5b | Late joiner placement: beside the leader vs nearest safe ledge | Immediate join timing, no spawn shield, encounter script, team supplies | When to confirm the join | Time to first voluntary action, defeats in the first 10 seconds |
| P5c | Late joiner protection: none vs brief shield ending on first action | Immediate join at safe ledge, encounter script, team supplies | When to confirm the join | Time to first voluntary action, defeats in the first 10 seconds, change in team supplies |
| P6 | Whether one assigned player obstructs by repeated pulls, hoarding or an idle ready check, compared under open vs bounded rules | The rules of P1, P4a and P4b | For the others, any permitted response | Which obstructions the rules stopped, what the others could still do, waiting time |
| P7 | Removal vote rules in a consenting group: open majority vote with no reason, notice or repeat limit vs bounded vote requiring a stated reason, subject notice, 3 of 4 majority and a 60 second repeat cooldown per target | Four players, shared room, active-player prompt | Whether to call a vote, stated reason, response when targeted | Votes initiated, active-player removals, waiting time, actions available to unaffected players |

**Measures.** An accepted assist is an offer the recipient accepted, or a pull the recipient marks as wanted straight afterwards. An unwanted move is a pull the recipient marks as unwanted or one that cut off an input in progress. A repeated interruption is a pull or offer sent within 10 seconds of a decline or of the previous unwanted move. Waiting time is the time either player spends idle for the other’s response. Completion time is logged and excluded from any claim about preference, as `CONTRIBUTING.md` requires.

**Conditions for P6 and P7.** Deliberate obstruction and test removal votes are run only in a playtest group whose members have all agreed in advance that a partner may be asked to obstruct or call votes. The facilitator assigns the role. Any participant can end the session at any point without giving a reason. The session has a fixed length and ends with a debrief. P6 and P7 are never run with matched strangers or on a live service. Reports leave out player identities and recordings.

**Reporting.** A report follows `CONTRIBUTING.md`. It states the question before the result, gives the number of attempts and pairs, and keeps observations apart from explanations.

## 6. Counterexample

The recommendation breaks down or reverses in these cases.

- **X1, a teammate who cannot answer.** G190 names a fallen teammate. P2 considers the additional case where that player cannot answer a prompt. An automatic recovery is the better default there, which reverses the offer rule and matches H4.
- **X2, a rescue in motion.** The focus string for G160 names rescues in motion. A prompt during a fall can expire after the moment it was meant to save. An automatic catch with a way to cancel afterwards may serve better.
- **X3, partners who already agree.** In a similar pair that has played together, nearly every offer would be accepted. The prompt then adds waiting and prevents nothing. H2 predicts this cost.
- **X4, modes where interference is the game.** O1 records that Among Us gives players reasons to misrepresent evidence. The focus strings for G293, G539 and G546 name rivals or possible threats. Entering such a mode is the agreement. The offer rule applies to allies and has no place between declared opponents.
- **X5, mishaps as the purpose.** O9 records a genre label whose player decision is a simple task whose mishaps create conversation. A group that chose such a session may want the unrequested pull. A consent prompt could remove the event the session exists to produce.
- **X6, a shared failure that is the design.** The focus strings for G138 and G404 name staying together and specialised roles. Removing every shared failure, as B122 proposes for one job, would remove the dependence those designs ask for.
- **X7, taking as the dilemma.** O7 records supplies that keep one group alive at another group’s expense. Marked shares would settle that decision in advance. This reverses B123.

## 7. Falsifying observation

Each observation would weaken the recommendation if a run produced it.

- **F1.** Unwanted moves are as rare with the automatic pull as with the offer, and waiting time is higher with the offer. The prompt then costs time and prevents nothing.
- **F2.** Mixed pairs show no more unwanted moves than similar pairs under the automatic pull. This weakens H1 and the case for treating pair composition as a matchmaking concern.
- **F3.** Repeated interruptions under the offer rule equal or exceed unwanted moves under the automatic pull. The offer has then moved the interruption without reducing it, which weakens H3.
- **F4.** New players in mixed pairs decline most offers, then fail the climb or stop playing more often than new players who were pulled. The right to decline then costs the players it was meant to protect.
- **F5.** The newer partner in P3 picks the same job and is taken over as often in both versions. This weakens H5 and B122.
- **F6.** In P4a and P4b, marked shares and a bounded door rule produce no fewer players left behind and more waiting. This weakens H6 and B123.
- **F7.** In P6 and P7, the assigned player stalls the group as long or triggers as many active-player removals under bounded rules (visible countdown, stated reason, subject notice, majority threshold and 60 second repeat cooldown) as under open rules (unanimous wait with no timer, or unrestricted instant kick votes). The limits and defaults in H7 are then insufficient.

## 8. Linked corpus entries

**New designs, all `unaudited`.**

- [B121](../../designs.md#b121), Ask before moving a teammate.
- [B122](../../designs.md#b122), Give the newer partner a job that cannot fail the team.
- [B123](../../designs.md#b123), Limit what one player can spend or start for everyone.

**New troubleshooting slugs in [problems.jsonl](../../problems.jsonl), all `unaudited`.**

- `let-allies-decline-displacement`, Let a player refuse an ally’s pull.
- `place-late-joiners-safely`, Start a late joiner in a state they can recover from.
- `bound-ready-checks-and-kick-votes`, Stop one absent or hostile player from holding a team in place.

**Anchor entries, both `unaudited`.**

- [B046](../../designs.md#b046), Build cooperation around distance between partners.
- [B113](../../designs.md#b113), Give a late arrival an immediate contribution.

**Related existing entries and the difference.**

- [B038](../../designs.md#b038) prices a rescue for the helper. B121 gives the recipient a say.
- [B036](../../designs.md#b036) makes shared food a negotiation. B123 limits what one player can take without one.
- [B055](../../designs.md#b055) drafts a team around a weakness. B122 concerns which job a newer partner can hold.
- `cancel-stale-vote` closes a vote whose subject has left. `bound-ready-checks-and-kick-votes` limits a vote or check that stalls.
- `notify-each-resuming-player` addresses a prompt to the right player. `place-late-joiners-safely` concerns the state a joiner starts in and is the troubleshooting counterpart to B113.
- `limit-imitation-contact` applies W04 to computer rivals. `let-allies-decline-displacement` extends it to allies as H8.
- `stress-shared-harvest` applies W33 to wildlife. B123 applies the same pressure to a team’s own supplies.

## 9. Unrun tests

P1, P2, P3, P4a, P4b, P5a, P5b, P5c, P6 and P7 have not been built or run. The observe lines of B121, B122 and B123 and the verify lines of the three new slugs describe the same unrun tests. No result, count or player quote exists for any of them. No consenting playtest group has been recruited.
