# What changed in play?

Use these interviews to choose between design alternatives. The strongest cases describe an earlier version, the problem it created for a player and the change the team tried. A retrospective can establish what a developer remembers trying. It cannot isolate the cause of a game’s commercial or critical success.

[Episode register](war-stories.csv) covers all 33 entries in the two-page Ars Technica *War Stories* series index checked on 2026-12-17. There are 29 game or franchise episodes, one NES launch history and three screen production entries. Eleven game episodes cover subjects beyond the atlas’s existing game and series references. The [genre comparisons](mechanics.md) retain their original D numbers.

## W21. Show the threats a player needs to compare

**Evidence.** The Slay the Spire developers describe three versions of combat information. With hidden moves, players lacked a basis for deciding how much to defend. Selecting an enemy exposed its plan but made a fight with several opponents a memory task. The team then displayed a compact forecast above each opponent. In the Ars video, compare the selected enemy panel at 05:35 with the four simultaneous indicators at 06:14. At 06:25 an attack symbol and its value remain visible while the player considers a card.

**Design inference for D09 and D20.** Distinguish uncertainty about the next draw from uncertainty about what the current hand must solve. A visible incoming attack makes a weak defensive card valuable under a particular condition. That gives the player a reason to reconsider what belongs in the deck. A permanent preview of every future turn could remove the need to build for uncertainty.

**Test.** Keep the hand, enemy plans and draw order fixed. Give separate groups identical forecasts, either one at a time on selection or all together. Before the first play, ask how much damage is coming and which enemy can be ignored. Record incorrect totals, repeat inspections and changes of plan. If answers improve but play is unchanged, check whether the hand actually offers competing responses.

## W05 and W16. Decide what deserves a pause

**Evidence.** Diablo’s real-time prototype let a click on a skeleton produce an immediate approach and attack. Civilization’s original real-time zoning experiment left the designer watching growth. Its turn-based design gave players more direct decisions and time to coordinate them. Both experiments changed more than the clock.

**Design inference for D11 and D14.** Use continuous time when the consequence of one action sets up the next. Allow deliberation when several commitments compete for the same resource. A real-time dungeon with a tactical pause and a turn-based empire with simultaneous animations can both follow that rule.

**Test.** Keep the available orders and outcomes identical. Compare continuous time, pause on demand and explicit turns. Increase the number of simultaneous fronts. Count orders revised after players discover information they had already been shown. Also measure idle time after they have decided. The crossover between missed information and unnecessary waiting matters more than the genre label.

## W17 and W13. Protect the decision behind a difficult jump

**Evidence.** Dead Cells accepts some jumps immediately after a ledge and corrects some near landings. Crash Bandicoot’s designers describe the tradeoff of showing the hero from the front. The pursuer becomes visible, but the player sees less of the path ahead.

**Design inference for D06.** The same missed jump can be an input problem, a late view of the landing or a poor choice under pressure. More input tolerance cannot teach a route that appears too late.

**Test.** Record when the target first appears, when the player presses jump and when the last legal takeoff passes. Compare a longer view with a short grace period independently. A better view should change first attempts. A grace period should rescue a cluster of near misses. Check that neither change enables skipping the obstacle entirely.

## W18 and W15. Preserve the skill when removing a weapon

**Evidence.** Subnautica’s scanner requires a close approach and sustained tracking of a moving animal. Its design director contrasts that interaction with temporarily freezing a creature. In Oddworld: Abe’s Oddysee, possession makes the guard’s weapon available in particular circumstances while leaving Abe dependent on his environment.

**Design inference for D18 and D21.** Keep the aiming challenge when curiosity is the goal. Limit access to force when route planning is the goal. Both approaches give the player a reason to study an opponent before acting.

**Test.** Compare a scan completed at first sight with one requiring continued tracking. Watch whether players learn a movement pattern or simply wait for a stationary target. For possession, remove the guard from the next room. If progress still assumes a weapon, the temporary power has quietly become mandatory.

## W32 and W22. Decide which consequences players must understand

**Evidence.** Thief’s team describes guards who grow suspicious before attacking and sound that helps the player interpret the surrounding space. Amnesia’s designer describes removing the hard failure condition tied to low sanity while retaining unsettling effects. This concerns sanity specifically. Other dangers remain.

**Design inference for D05 and D19.** A stealth player needs to know whether a correction worked. A horror player can fear an uncertain future while still understanding how to act now. Concealing the success of every evasive action makes the two experiences hard to distinguish from arbitrary punishment.

**Test.** After a near detection, ask what the guard knows and what the player would do next. After an unsettling effect, ask which immediate actions remain possible. Preserve uncertainty about future danger only when players can still explain why they chose their next move.

## W20 and W25. Audit the answer as carefully as the clue

**Evidence.** Return of the Obra Dinn’s language work exposed dependencies between grammar, available death descriptions and the evidence visible in a scene. The designer describes changing some scenes. Blade Runner varied the identity of certain characters and supplied different clues accordingly.

**Design inference for D17.** A deduction has to be discoverable, distinguishable from its nearest alternative and expressible in the available answer format. Translation and randomisation can each break one of those conditions while leaving the others intact.

**Test.** For each possible identity, list a supporting observation, a clue that excludes the closest rival and the exact answer the interface permits in each language. Give the same evidence to a second reader without the answer list. If the answer becomes obvious only after viewing the choices, check whether grammar or a missing alternative gave it away.

## W33 and W27. Check which parts of the world survive contact with players

**Evidence.** Ultima Online’s players cleared wildlife faster than the intended ecology could operate. Changes to rewards and replacement rates proved insufficient. In Total War: Rome II, battle location data revealed large areas that players seldom saw. In one case abundant activity removed an encounter. In the other, activity concentrated elsewhere.

**Design inference for D12 and D18.** A world can contain a working system that almost nobody experiences. Measure the opportunity to see an interaction before measuring whether people enjoy it.

**Test.** Run a fresh group through a region, then repeat after heavy harvesting. Count how many newcomers can see a predator find prey before either disappears. On a campaign map, compare reachable battle sites with actual encounters by region. Change the incentive or route to an underused region before expanding its content. Deliberately rare discoveries need their own target.

## Reading the register

W numbers follow the archive order on the inspection date. Publication dates and durations are the archive’s listings. The episode key is the final identifier in the Ars video page path. The interview cue identifies the topic to find in the publisher’s transcript. The observation column summarises the account. The test question is our own.

G and N references point to [credited games](games.csv) and [spoken references](mentions.csv). A version match identifies a different release of the same game. A series match is a related example only. The 1994 arcade Alien vs. Predator in G185 is a different game from the PC shooter discussed in W28. The Dead Space entry G506 is the remake. W26 concerns the original.

The register is based on the publisher’s episode descriptions and interview transcripts, with a visual check of W21. The entries are draft research. The tests have not been run. No recommendation percentages or reception claims are inferred from the interviews.
