# R6. Ethical monetisation and long-term retention

## Research question and scope

**What brings players back when absence carries no penalty?** Let a visitor ask for another cup of tea. Keep the request available and test whether naming the next ingredient gives the player a reason to return. Check separately whether a price summary, deadline or login streak changes the decision to leave.

Start with [B082](../../designs.md#b082) and [B104](../../designs.md#b104). All entries are `unaudited`. No playtests have been run. All prices use fictional currency. No real purchases take place. These comparisons can test cost predictions and voluntary visits over a short interval. They cannot establish willingness to spend real money or long-term retention.

## Referenced games, genre labels, comparisons, interviews and mentions

[games.csv](../genre-atlas/games.csv) identifies each credited release by year and platform. The three designs use eleven examples from eleven distinct releases. G311 is an additional interview reference. The catalog gives no patch versions. G523 has a sample frame at 02:04:33. The other rows below have no recorded frame time.

| ID | Credited release | Year | Platform | Study focus |
| --- | --- | --- | --- | --- |
| G102 | Gradius | 1985 | Arcade | hold upgrades for a later purchase |
| G311 | Sid Meier’s Civilization | 1991 | DOS | convert exploration into settlement decisions |
| G338 | Lemonade Stand | 1973 | Legacy Computer | price stock under uncertain demand |
| G355 | Seaman | 1999 | Dreamcast | build familiarity through repeated visits |
| G367 | Stardew Valley | 2016 | PC | choose a day’s priorities before exhaustion |
| G368 | Animal Crossing | 2002 | GameCube | revisit neighbours on a real calendar |
| G430 | Dōkyūsei | 1992 | PC-98 | manage a calendar of possible encounters |
| G523 | Slay the Spire | 2019 | PC | balance immediate defence against future draws |
| G528 | Progress Quest | 2002 | PC | observe advancement without tactical input |
| G529 | Farmville | 2009 | Browser | schedule harvests around return visits |
| G531 | Cookie Clicker | 2013 | PC | convert manual output into passive production |
| G554 | Wanderstop | 2025 | PC | prepare tea through a repeated routine |

[genres.csv](../genre-atlas/genres.csv) supplies these selected labels and study chapters. The last column lists only the references used here. A mention identifies a caption, and a game ID identifies a credited release.

| Tag | Label | Kind | Chapter | References |
| --- | --- | --- | --- | --- |
| `horiz` | Horizontal scrolling shooter | topic | C07 | G102 |
| `tbs` | Turn-based strategy | topic | C19 | G311 |
| `management` | Management simulation | topic | C21 | G338 |
| `farm` | Farm management | topic | C21 | G367, G529, N137 |
| `pet` | Virtual pet | topic | C22 | G355, N144 |
| `daily` | Life simulator | topic | C24 | G367, G368 |
| `mmo` | Massively multiplayer online RPG | topic | C28 | N177 |
| `dating` | Dating simulation | topic | C30 | G430 |
| `deckbase` | Deckbuilding | analytical subdivision | C37 | G523 |
| `idle` | Idle | topic | C38 | G528, G529 |
| `clicker` | Clicker | topic | C38 | G531, N227 |
| `cozy` | Cozy | lens | C41 | G367, G368, G554 |

[mentions.csv](../genre-atlas/mentions.csv) locates four title references. N137 Hay Day is at C21, 01:15:31. N144 Tamagotchi is at C22, 01:17:44. N177 Ultima Online is at C28, 01:29:52. N227 Cow Clicker is at C38, 02:06:16. None of those captions establishes a payment rule.

**Catalog gap.** Neither `games.csv` nor `genres.csv` records real-money pricing, cosmetic shops, timed banners or login streaks. The atlas classifications and tests have not been human reviewed. The comparisons and interview cues below locate the evidence for the underlying decisions.

## Observed rules

The [atlas comparisons](../genre-atlas/mechanics.md) describe four decisions. Chapter times locate discussions.

- **D20. Make refusing a reward interesting** (C37 at 02:01:23). In G523 a card costs energy to play and can displace a future draw even if the player never plays it.
- **D12. Make a shortage traceable** (C21 at 01:11:53 through C25 at 01:20:11). In G367 the scarce resource is the day itself.
- **D14. Attach growth to a decision the player still makes** (C26 at 01:22:02 through C28 at 01:25:41 and C38 at 02:05:38). An investment in G531 can automate an action the player previously performed.
- **D11. Move the decision earlier when removing direct control** (C19 at 01:02:46 and C20 at 01:07:17). G311 gives the player time to compare long investments.

The game rows add three distinctions. G102 concerns saving upgrades for a later purchase while G338 concerns the seller’s choice of a price. G368 puts neighbours on a real calendar while G529 connects harvests to return visits. G528 concerns watching advancement without tactical input.

The [Ars Technica War Stories register](../genre-atlas/war-stories.csv) records two development accounts. The times below are episode lengths.

- **W16. Sid Meier’s Civilization** (G311, D11, September 23, 2019, runtime 12:14, “Zoning prototype and individual units”). The first prototype left long periods of observation. Turns allowed deliberate orders across a growing empire.
- **W33. Ultima Online** (N177, D12, December 21, 2017, runtime 07:23, “Wildlife removal by simultaneous players”). Players depleted wildlife faster than it could recover even after adjustments to rewards and replacement rates.

B082 proposes a changed ingredient request after an earlier conversation and asks which step players repeat without a reward. B104 proposes equal returns from different amounts of manual work and asks what players still choose to do after automation. Both are untested design prompts.

## Design hypotheses

Keep the cosmetic available and preserve progress through a missed day. Judge the result by what players choose to do on return and what they believe leaving will cost.

| Test | Prediction |
| --- | --- |
| P1 · B130 | A quote for whole packs will help more players predict whether they can still afford a second item. |
| P2 · B131 | A purchase deadline will increase perceived pressure and later regret. Withdrawing it before the choice should reduce both without reducing returns to brew. |
| P3 · B131 | A ticking countdown may make a temporary gap look permanent even when the return time is visible. |
| P4 · B132 | Keeping earned stamps should reduce visits made solely to prevent a reset while preserving visits to watch or brew. |
| P5 · B132 | Naming the ingredient before departure should bring more players back to make the requested tea even without an offer or a badge. |

## Playable comparisons

Use a private tea counter. Let players pick a leaf, steep it and serve the cup, or leave at any step. A cup pattern changes only its appearance. No action earns currency. Give each player one randomly assigned version of one test. Keep the controls, starting save, visitor, artwork and time available identical within each comparison. Record attempts, input settings and withdrawals by version.

Measure hours from the start of the first session. Leave the counter accessible for 72 hours without reminders, scheduled sessions or participation payments. Day one covers the first 24 hours. Day two ends at hour 48 and day three at hour 72. Record the first voluntary reopening after exit and each subsequent visit. Report two rates for each version. Divide the number who reopen and the number who reopen and brew by the total assigned to that version, including those who never return. Flag missing logs separately.

Before commitment, ask players to explain the total cost. Ask “What would you miss by leaving now?” and “Would you come back without this offer? What for?” In tests without an offer, ask what the player expects to find after skipping a day. Record the prediction before explaining the rule. Keep stated intent separate from the action taken.

At the choice, ask “How much pressure did you feel to act now?” After the 72 hours, ask everyone, including those who stayed away, “How much do you regret your choice?” Use separate scales from 1 (none) to 5 (a great deal). Report both distributions and missing responses by version. Separate regret about accepting from regret about passing. Ask why players returned only after the observation window. Record their explanations separately from the visit log. In P4 and P5 ask the pressure question at the first exit as “How much pressure did you feel to come back tomorrow?” Ask regret about returning or staying away.

### P1. Can I still afford the apron?

Start with 20 coins and zero tokens. The pattern costs seven tokens. The only pack contains five tokens and costs six coins. The apron costs nine coins. Show both prices and the pack terms together. Let players choose the pattern, the apron or neither. Both items stay available.

Change only whether the screen shows the minimum exchange and the balances after taking the pattern. In both versions one confirmation exchanges the minimum number of packs and applies the pattern. Backing out costs nothing. Ask for the prediction before that confirmation, even from players who intend to pass.

Two packs cost 12 coins and supply ten tokens. The pattern leaves eight coins and three tokens. The apron is one coin out of reach. Score the cost, each balance and the apron answer separately, then count fully correct predictions. Record changes of mind between the initial selection and confirmation. These amounts follow from the proposed prices.

### P2. What ends when the feature ends?

Give each player 20 coins. Price one pattern at 12 coins. Display it on the featured shelf for the first 24 hours. Show a preview, let the player prepare one cup, then show the final terms before the first opportunity to confirm, defer or decline. Players can also quit. Keep the wardrobe entry visible in every version, even when the item is unavailable. An owned pattern always remains usable.

| Version | Preview | Final terms for an unowned pattern |
| --- | --- | --- |
| A | Always available | The wardrobe still offers it after hour 24. |
| B | Available until hour 24 | The wardrobe stops offering it at hour 24. |
| C | Available until hour 24 | Remove the deadline before confirmation. The wardrobe still offers it after hour 24. |

Compare A with B for the deadline. Compare B with C for its removal after the same preview. Show the terms twice in every version. Only the purchase deadline changes. Ask what an owner and a player who waited can each do at hour 25. Record intent, confirmation, deferral and refusal separately. Count wardrobe checks and brews on return even when both occur in one visit. Compare pressure and regret across all three versions.

### P3. Does the clock imply a last chance?

Use a separate save with 20 coins. In both versions display “12 coins. Leaves at hour 24. Back at hour 48 for 12 coins.” The pattern leaves and returns on that schedule. Add only a ticking countdown to departure in one version. Ask before the choice whether a player who waits can get the pattern at hour 25 and at hour 49, and for how much. Score “unavailable” and “available for 12 coins” separately. Count predictions of permanent loss apart from errors about the price.

### P4. What happens if I miss a day?

Start just after the second of three daily stamps. Opening on a new day adds one stamp automatically. The third awards a permanent cup badge once. In one version a missed day clears the incomplete count. In the other it stays put. Show the applicable rule. No shop opens. In both versions a visitor requests mint after an earlier plain cup. The brewer fills one pot automatically and stops. The tea keeps indefinitely. Players can open the pot view to watch a replay of the brew without serving it. The request waits indefinitely.

Ask what the counter will show if the player skips day two and opens on day three. Under a reset the player has one stamp. With cumulative credit the player gets the badge. Check these states on duplicate saves outside the voluntary visit counts. Leave actual attendance up to the player.

Record session length, exits at the stamp display, views of the brew replay and ingredient choices. Count a visit as solely protecting credit only when the player gives that reason and exits at the counter without watching or brewing. Keep unexplained exits separate. Compare the share of assigned players making each kind of visit. W16 motivates separating observation from orders. Applying that distinction to a tea counter is an extrapolation.

### P5. Will I come back for mint?

Use no shop, stamp count, badge or deadline in either version. After the same plain cup, show either “Next time, I’d like another cup” or “Next time, I’d like mint tea.” Only advance knowledge of the ingredient changes. On return the visitor asks for mint in both versions. The same full pot waits. Allow players to serve it plain, add mint, watch the brew replay or leave. Compare the share of all assigned players who return and serve mint. Also count all returns so a better prediction of the order cannot be mistaken for an extra visit.

## Counterexample

At a shared tasting the host divides one pot among the guests present. If the host serves the last portion at hour 24, a late guest cannot join that tasting. Removing the time from the invitation would make the missed opportunity harder to predict. Keep the serving deadline visible and let the cup pattern remain available. W33 documents depletion of shared wildlife. The shared pot and invitation are an extrapolation.

## Falsifying observation

- **P1.** Weaken the case for the summary if players predict all balances and apron affordability as accurately without it. A higher confirmation rate alone gives no evidence of understanding.
- **P2.** If B produces no more pressure or regret than A and C, the proposed cost of the deadline lacks support. If C reduces visits to brew compared with B, withdraw the prediction that removal preserves those visits.
- **P3.** If players predict permanent loss as often without the countdown and identify both times equally well, the clock does not explain the error.
- **P4.** If cumulative credit leaves the share of players who return solely to protect stamps unchanged or reduces visits to watch or brew, reconsider the proposed benefit.
- **P5.** If the same share returns in both versions but more returning players serve mint after the preview, the cue helped them prepare. That result weakens the claim that it brought them back.

## Linked corpus entries

| Proposed design | Troubleshooting slug | Tests |
| --- | --- | --- |
| [B130 · Show the total cost before the first commitment](../../designs.md#b130) | [`state-offer-totals-in-one-unit`](../../problems.jsonl) | P1 |
| [B131 · Let players leave a cosmetic for another visit](../../designs.md#b131) | [`stop-countdowns-on-returning-stock`](../../problems.jsonl) | P2, P3 |
| [B132 · Keep a visitor’s request through a missed day](../../designs.md#b132) | [`count-visits-without-resetting-streaks`](../../problems.jsonl) | P4, P5 |

### Related existing entries and the difference

- **B130.** [B039](../../designs.md#b039) (G102) commits to an upgrade at pickup or holds for a later purchase, and [B077](../../designs.md#b077) (G338) prices stock under uncertain demand. B130 checks whether a multi-unit exchange quote shows the remaining budget before the first spend. [B056](../../designs.md#b056) checks what a permanent investment lets the player attempt. `measure-net-flow` checks the economy after the last upgrade and `recover-from-zero` checks whether production can restart. `state-offer-totals-in-one-unit` checks the predicted balance before the first exchange.
- **B131.** [B081](../../designs.md#b081) asks which activity to miss within a day. [B082](../../designs.md#b082) (G368, G529) tracks what changes on a calendar or harvest between visits. B131 asks whether leaving ends access between visits and tests removing a purchase deadline without added pressure or regret. `defer-mission` separates postponement from rejection in the saved quest state. `stop-countdowns-on-returning-stock` keeps the schedule fixed and tests whether players understand it.
- **B132.** [B082](../../designs.md#b082) (G355, G554) changes an ingredient request and lets late visitors catch up without a penalty, and [B104](../../designs.md#b104) (G528, G531) tests what players still do manually after automation. [B112](../../designs.md#b112) restores a forgotten goal. B132 keeps the request intact and tests the cost of a gap separately from advance knowledge of the request. [B024](../../designs.md#b024) spends a streak during play. `stop-automation-at-risk` interrupts a running action when danger changes. `count-visits-without-resetting-streaks` preserves credit across days and distinguishes a visit to protect it from a visit to watch production.

## Unrun tests

No one has built or run any comparison from P1 through P5 or any plan in the `observe` and `verify` fields. There are no playtest results.
