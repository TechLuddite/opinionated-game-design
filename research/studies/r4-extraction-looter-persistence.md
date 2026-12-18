# R4. Extraction games, looter shooters and persistent worlds

## Research question and scope

**What makes leaving early a satisfying choice?** Test whether a safe exit still feels worthwhile when it saves a second useful item after the first is already secure. Ask what they chose to save before resolving any combat.

All entries are `unaudited`. No playtests have been run. The first comparison changes only what survives defeat. Separate trials examine the next expedition and what a rival learns from a departure call.

## Referenced games, comparisons and interviews

The rows in [games.csv](../genre-atlas/games.csv) identify the credited releases by year and platform. The last column gives the atlas study focus. The catalog does not specify patch versions for these comparisons.

| ID | Credited release | Year | Platform | Study focus |
| --- | --- | --- | --- | --- |
| G267 | Gears of War | 2006 | Xbox 360 | move between pieces of cover |
| G317 | Invisible, Inc. | 2015 | PC | extract before security escalates |
| G348 | Factorio | 2020 | PC | trace a shortage upstream |
| G399 | Diablo | 1996 | PC | weigh deeper loot against the return trip |
| G400 | Diablo II | 2000 | PC | combine skill investments and item modifiers |
| G404 | World of Warcraft | 2004 | PC | coordinate specialised party roles |
| G505 | Signalis | 2022 | PC | decide what to leave behind |
| G518 | Rogue Legacy | 2013 | PC | adapt to an heir’s traits |
| G537 | Terraria | 2011 | PC | craft equipment to explore deeper regions |
| G539 | Infiniminer | 2009 | PC | excavate resources while opposing another team |
| G540 | Teardown | 2022 | PC | prepare a route before tripping an alarm |
| G546 | DayZ | 2018 | PC | judge whether another survivor is a threat |

## Observed rules

The [atlas comparisons](../genre-atlas/mechanics.md) describe the following distinctions. Chapter times locate the discussion. The atlas classifications and tests have not been human reviewed.

- **D19. Change what death costs** (C36 at 01:57:43 and C37 at 02:01:23). Rogue Legacy carries part of a reward to the next heir.
- **D14. Attach growth to a decision the player still makes** (C26 at 01:22:02 through C28 at 01:25:41 and C38 at 02:05:38). In Diablo II, an item can change which skill merits further investment.
- **D09. Choose where the uncertainty belongs** (C18 at 00:58:46 and C19 at 01:02:46). In Invisible, Inc., security escalates as the player spends time gathering information.
- **D12. Make a shortage traceable** (C21 at 01:11:53 through C25 at 01:20:11). In Factorio, a player can trace a stalled belt back to a missing ingredient.

In [genres.csv](../genre-atlas/genres.csv), the tag `extraction` has the label Extraction shooter, study chapter C15 and the player decision "Decide when accumulated loot is worth leaving with". Its game list is blank, as is the list for `looter` (Looter shooter, C15, "Evaluate rewards against a preferred combat build"). No game in the table above carries either tag. `mmo` (Massively multiplayer online RPG, C28) lists G404 and N177, N178 and N179.

The [interview register](../genre-atlas/war-stories.csv) records two accounts used below.

- **W33. Ultima Online** (December 21, 2017, “Wildlife removal by simultaneous players”). Players removed wildlife faster than it could recover even after changes to rewards and replacement rates. [N177](../genre-atlas/mentions.csv) locates the Ultima Online caption at C28, 01:29:52. The interview supplies the account of depletion.
- **W01. Gears of War** (May 26, 2022, “Gridlock playtest”). Cover and side routes gave players a firing angle without a statistical bonus for hiding.

B039 asks when to accept a pickup. B087 asks what makes a return worthwhile. The protected slot, starter prices and boarding rules below are proposed tests.

## Design hypotheses

**B124.** Keep a second find worth saving after a deposit. If a crew can name what the exit secures, the offer in the next room should affect whether it leaves. A higher departure rate alone cannot establish satisfaction.

**B125.** A veteran’s faster tool may remove a newcomer’s first profitable route even if the starter tool can still open every door. A private share could preserve that route while the veteran keeps the time advantage.

**B126.** Announcing the dock may make the last turn of cover worth a valuable part. That choice depends on whether a rival has to travel to the dock.

## Playable comparisons

### B124. What stays in the pack?

Start each trial at a safe lift with a coil worth four credits and a fuse worth two. Show the offer behind one more door, either one credit or five. Both parts fit. The lift always takes two safe turns and delivers everything carried. The goal is to bring home credits.

1. **Full risk.** Keep both parts in the pack. Take the lift now or enter the room. Defeat destroys the pack.
2. **One deposit.** Before the same choice, let the player send either part home for free. A deposited part survives defeat and cannot be exchanged. Allow refusal. The deposit takes no turn and frees no usable space.
3. **Resolve the room.** Give the player one shot at a sentry behind two shutters. They choose a shutter, then toss a fair coin to locate the sentry. A hit secures the offer and the lift. A miss ends the trip. Keep the weapon, ammunition, sight lines, enemy response and lift fixed. No patrols arrive and no alarm rises.

Run both offers under both rules and record the attempt count and input method for each condition. Vary the order across players and reset the inventory each time. For example, with the coil safe and five on offer, leaving secures six in total. Continuing risks the fuse for five more and returns either four or eleven. With no deposit the same shot returns zero or eleven. These are payouts from the rules.

At the fork, record the offer, deposit or refusal, exposed items and value, intended gain and choice. Divide immediate lift choices by all recorded lift-or-room choices. Keep every room choice in the denominator even if the player dies. A compulsory lift after a hit never counts as an early departure. Record abandonment before the decision separately. Report counts by rule and offer, including players who declined the deposit.

Before any coin toss, ask “What did you secure?” and “Would you make that choice again?” Have players rate satisfaction with the choice from 1 (very dissatisfied) to 5 (very satisfied). Compare each player’s ratings across rules and report exit ratings separately from ratings for continuing. Preserve their reasons separately from payouts.

**Check for repeated resets.** In a separate economy trial, charge one turn to reach the lift with the two parts. Allow an immediate reset after a deposit. Over twelve turns, compare selling protected coils after each reset with taking the two-turn lift every trip. Then allow a part recovered after failure or reset to be used only for crafting until a successful extraction. Include a sequence of resets followed by one exit to check whether a single trip releases every earlier deposit for sale. Track resale of crafted goods as well as credits.

### B125. Who gets the next crate?

Use a fresh board for each pair. A newcomer with no savings can spend the last charge of a starter drill on a private locker worth two or a shared crate worth five. Both jobs start on turn one and take three turns. A returning rival always starts on the crate on turn two. The first opener takes its contents. An unsuccessful attempt still consumes the charge. Show both tools and start times before the newcomer commits.

Compare a rival with the same three-turn drill against one carrying a one-turn cutter bought with a previous five-credit haul. Keep the rival’s route, the newcomer’s kit, extraction and stock fixed. The newcomer can replace a drill for three credits. Record the chosen route, who opens first, take-home credits and whether the newcomer can start another job. Compare first attempts across fresh pairs so familiarity cannot substitute for better gear.

Repeat the race with a separate five-credit share for each finisher. For a price check, keep the original crate rule and compare replacement prices of two and three at each gear level. A loss of access at a fixed price implicates the race. A loss after the same locker payout implicates purchasing power. The prices simulate a change in the market. They do not establish that trading caused inflation.

### B126. Who can reach the dock?

Use a consenting crew and one consenting rival. Give the crew a coil worth four and a fuse worth two. Announce the call rule. The rival secretly picks a dock to watch. The crew chooses one of two equal docks and either carries the fuse or spends it to arm a shield from cover. Both calls start the same two-turn wait. In one round everyone hears the departure time. In the other the call also names the dock. Alternate the order and reset positions.

After the call the rival may stay or switch once. The rival cannot see whether the crew is at the watched dock until boarding starts. A rival at the correct dock can fire on turn one. Switching uses turn one and permits a shot on turn two. A hit stops boarding. The shield blocks only a turn-two shot. A crew that boards keeps its remaining cargo. Record initial watches, switches, fuse use, first possible shot and successful departures.

Test late entry separately. Replace the rival with one who joins at the start of turn two, first on the active ramp and then one full move away. Movement consumes the turn. Compare possible shots before boarding with those of a rival who watched the dock from the start. Keep late arrivals out of the banking trial.

## Counterexample

If the coil alone completes a repair and the fuse has no use or resale value, a deposit completes the job. An immediate reset can then beat a safe return on time. For a recovery mission, let the deposit finish the contract and count it as success. Requiring another trip to the lift would test patience after the objective is complete.

## Falsifying observation

Weaken the case for one deposit if players who understand what they can lose enter the room equally often for one credit and five, rate immediate exits no higher than under full risk and show no greater willingness to repeat those exits. If the cutter changes neither starter access nor route choice, the proposed gear barrier lacks support. If naming the dock changes neither switches nor shield use, check the spawn trial before attributing losses to the call.

## Linked corpus entries

Starting entries are [B039 · Make picking up an upgrade a commitment](../../designs.md#b039) and [B087 · Make turning back a successful expedition](../../designs.md#b087).

| Proposed design | Troubleshooting slug in the corpus |
| --- | --- |
| [B124 · Leave something worth extracting after a deposit](../../designs.md#b124) | [`price-a-protected-reset`](../../problems.jsonl) |
| [B125 · Keep a first expedition viable against better gear](../../designs.md#b125) | [`check-starter-buying-power`](../../problems.jsonl) |
| [B126 · Decide what an extraction call gives away](../../designs.md#b126) | [`check-extraction-spawn-timing`](../../problems.jsonl) |

**Related existing entries and the difference.**

- [B087](../../designs.md#b087) asks which find makes turning back worthwhile, and [B042](../../designs.md#b042) prices carrying capacity. B124 tests keeping a second item at risk after one item is already banked.
- `stress-shared-harvest` applies W33 to shared wildlife depletion, and `recover-from-zero` keeps a basic recovery affordable. `check-starter-buying-power` tests whether rising shared-market tool prices lock out newcomers whose starter tools break.
- `flank-from-cover` applies W01 to side routes in cover, and `place-late-joiners-safely` handles cooperative drop-ins. `check-extraction-spawn-timing` separates active exit camping from hostile spawns placed directly on an extraction ramp.
