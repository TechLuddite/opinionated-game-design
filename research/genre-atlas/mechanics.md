# What makes a mechanic travel?

Keep the choice the player cares about. Change the cost of making it until it fits the new genre. In a racing game, taking the outside line can cost a second. In a dungeon, taking the long route can cost the supplies needed to get home. The reason to consider both routes matters more than the shape of the fork.

These are design hypotheses. The chapter references locate the historical discussion. The comparisons and proposed tests are original. Percentages refer to English Steam recommendations for the whole game on 2026-12-17. Sample sizes and app IDs are in [reception.csv](reception.csv). No test below has been run.

## Movement and attention

### D01. Give the player a reason to leave the best line

C02 at 00:03:53. OutRun (G019), Crash Team Racing (G027), Burnout (G025), Twisted Metal (G030).

OutRun turns a bend into a choice of future scenery and difficulty. A fork makes the player curious about a route they missed. A kart racer can put a pickup outside the quickest line and make a slower corner worthwhile immediately. Burnout pays for proximity to traffic with boost. Twisted Metal goes further. A vehicle can turn away from the road entirely because facing a rival matters more than moving forward.

**Test.** Put a pickup one car width off the ideal line. Watch the same driver while leading and while trailing. If both states produce the same route every lap, check whether the reward always outweighs the detour or never does. A time trial needs a different reason to deviate, such as a risky shortcut.

### D02. Give a bounce a destination

C03 at 00:08:47 and C09 at 00:27:04. Pinball (G036), Yoku’s Island Express (G038, 95%), Hollow Knight (G497, 97%).

A missed pinball shot can make a second recovery exciting. A missed shot on a familiar journey can make returning to town tedious. Yoku gives a difficult shot a geographical meaning. The player can see somewhere they want to go, learn the launch and remember it as a route. Hollow Knight makes a different bargain. A new traversal ability can change many old rooms at once.

**Test.** Ask players to make the same trip immediately after discovery and again several objectives later. Compare a permanent shortcut with a repeat launch. Keep the repeat if players deliberately choose it when the shortcut is free.

### D03. Change who sends the ball back

C05 at 00:10:46 through C07 at 00:20:07. Pong (G047), Breakout (G058), Space Invaders (G080), Arkanoid (G061).

Pong makes an opponent move. Breakout turns a return into an attempt to change the board. Opening a channel to the far side of the wall feels earned because a well-placed contact can produce several later hits. Space Invaders gives the formation its own threat. Clearing enemies creates space while the accelerating survivors make timing harder. Arkanoid adds a second reason to leave the perfect interception point when a pickup falls.

**Test.** Let players predict the result of the next contact. If they can explain the rebound but never aim at a particular opening, the board is doing too little. If nobody looks at the ball once a pickup drops, the reward is doing too much.

### D04. Decide who controls exposure

C04 at 00:09:20 and C15 at 00:49:21. Time Crisis (G039), DOOM (G252), Resident Evil 4 (G266), Gears of War (G267).

Time Crisis puts a consequential choice back into a guided route. Hiding buys safety while the clock runs down. DOOM makes movement itself a defence, so an empty lane has offensive value. The original Resident Evil 4 asks the player to plant their feet to aim. The seconds a pursuer spends closing the gap become a visible price for precision. Gears of War moves that commitment to the edge of cover.

**Test.** Give the same enemy a long approach in one room and a short approach in another. Record where players stop aiming and begin moving. If they can hold the trigger in both rooms without changing position, exposure is free.

### D05. Let players read the escape route

C07 at 00:20:07, C08 at 00:25:18, C13 at 00:44:04 and C14 at 00:46:23. Pac-Man (G005), Robotron: 2084 (G236), DoDonPachi Resurrection (G107), Cuphead (G230, 96%).

Pac-Man asks which junction will still be safe several turns from now. A power pellet lets a saved escape become an attack. Robotron separates aim from movement, so fleeing can also clear the next route. A dense bullet pattern works when movement can be planned through a stable gap. Cuphead gives particular projectiles extra value by letting a player deliberately parry them. A blanket rule to avoid every hazard would remove that decision.

**Test.** Freeze the action just before a collision. Ask players to point to the route they intended and the threat that closed it. Count unreadable deaths separately from execution errors. Test at the smallest intended display size.

### D06. Price a failed jump in learning time

C09 at 00:27:04. Super Mario Bros. (G002), Prince of Persia (G162), Super Meat Boy (G161, 93%), Celeste (G004, 97%).

The first Mario course puts a moving power-up on a path where a novice can discover the effect of contact. The Nintendo interview listed in the reading notes explains the teaching intent. Prince of Persia asks for a measured run-up. Celeste turns a room into repeated experiments with one scarce dash, while Super Meat Boy lets the player test a new line almost immediately. A severe jump can remain inviting when the player can try a particular correction while the previous attempt is still fresh.

**Test.** Keep the obstacle fixed and vary only the return trip. Record time from failure to the next meaningful input, then count distinct approaches before quitting. Separate intentional preparation from a walk back through solved terrain.

### D07. Decide whether a crowd is a threat or a resource

C10 at 00:35:05 through C12 at 00:41:39. Final Fight (G181), Street Fighter II (G192), Dynasty Warriors 2 (G205), Devil May Cry (G208), Super Smash Bros. (N057).

A throw in Final Fight can turn bodies on both sides into one manageable group. In a duel the threat is a rival who can learn the player’s habit. Dynasty Warriors 2 makes crowds evidence of power and draws attention toward objectives beyond them. Devil May Cry adds a reason to vary an already successful attack. In a platform fighter, damage changes the distance a hit sends an opponent, so the edge becomes dangerous at different moments for each player.

**Test.** Give a player one efficient attack. If it solves every encounter, change the spatial problem before lowering its damage. Compare a surround, a guarded opponent and a vulnerable enemy near an edge. Look for a different opening choice in each.

### D08. Decide which action owns the beat

C16 at 00:54:24 and C37 at 02:01:23. Dance Dance Revolution (G274), Crypt of the NecroDancer (G498, 95%), Metal: Hellsinger (G279), Hi-Fi Rush (G280, 97%).

In a dance chart the beat is the answer. In NecroDancer the beat is also the enemy’s turn. Skipping a move changes the board. Metal: Hellsinger rewards synchronised fire and lets the player keep navigating between shots. Hi-Fi Rush coordinates a wider scene around the beat so an environmental cue can help recover timing after a miss.

**Test.** Have a novice deliberately miss one beat. Observe whether they can identify the next safe action without restarting. Test with visual cues and a calibrated audio offset. A missed beat that removes every route back into rhythm turns one error into a cascade.

## Decisions under uncertainty

### D09. Choose where the uncertainty belongs

C18 at 00:58:46 and C19 at 01:02:46. Microsoft Minesweeper (G281), XCOM: Enemy Unknown (G315), Into the Breach (G316, 93%), Invisible, Inc. (G317).

Minesweeper gives numbers that constrain unseen neighbours. XCOM asks what the squad will do if the first shot misses. Into the Breach shows incoming attacks before resolution. That makes pushing an enemy one tile an offensive move, a rescue and a way to waste an enemy turn. Invisible, Inc. prices the time spent looking for better information through escalating security.

**Test.** Replay the same position with enemy intentions visible and hidden. Count plans that rely on moving an enemy instead of killing it. If the hidden version produces cautious waiting, another layer of uncertainty may be crowding out the interesting move.

### D10. Make the next piece matter before it arrives

C18 at 00:58:46. Soko-Ban (G286), Tetris (G292 and G294), Puyo Puyo (G297), Tetris 99 (G293), Patrick’s Parabox (G489).

A box against the wrong wall can end a Sokoban solution because the player can no longer stand behind it. Tetris makes a similar spatial mistake survivable but expensive. The cost is paid in future placements. Puyo Puyo rewards a temporarily untidy board when the player can trigger a chain. Tetris 99 turns a clear into interaction with other players, so the right moment to cash in can depend on opponents.

**Test.** Compare a preview, an undo and a clean restart. Track which one produces more deliberate planning. A curated puzzle can support undo without losing its central inference. Undo during competitive falling blocks changes what opponents can rely on.

### D11. Move the decision earlier when removing direct control

C19 at 01:02:46 and C20 at 01:07:17. Civilization (G311), Dune II (G322), Desktop Tower Defense (G329), Plants vs. Zombies (G333), League of Legends (N110), Teamfight Tactics (N114).

Civilization gives a player time to compare long investments. Dune II makes looking away a cost. Tower defence removes most repeated attack commands and puts more weight on placement. Plants vs. Zombies makes an income plant compete with immediate protection for space and resources. A MOBA concentrates direct execution in one character. An auto battler puts much of the agency before combat in purchases, composition and position.

**Test.** Stop before the wave starts and ask what the player expects to fail first. Afterward, ask what they would change. If the answers are unrelated, show the first consequential interaction rather than adding another upgrade menu.

### D12. Make a shortage traceable

C21 at 01:11:53 through C25 at 01:20:11. SimCity (G342), Factorio (G348, 98%), The Sims (G356), Stardew Valley (G367, 98%), Euro Truck Simulator 2 (G373).

Factorio lets the player follow a stalled belt back to the missing ingredient. The satisfaction is seeing the same belt move again after one intervention. SimCity often needs an overlay because neighbourhood effects operate across distance and time. The Sims turns a badly placed object into a household problem. Stardew Valley makes the scarce resource the day itself. A trip to town can be worth more than another row of crops because it serves a personal goal. Driving a delivery yourself changes the reward again. The route becomes the activity.

**Test.** Introduce one delay with a known origin. Ask the player to locate it and predict the result of one change. If the game is about living through the routine, also ask which interruption they chose to keep. Speed is a poor measure of a satisfying day.

### D13. Change what the player is responsible for

C23 at 01:18:07 and C41 at 02:11:21. Papers, Please (G365, 97%), PowerWash Simulator (G359, 97%), Unpacking (G552, 93%).

Each game asks the player to inspect an object, compare it with a standard and take a small action. Papers, Please makes extra scrutiny consume time that could support a household. A correct decision can still harm the person at the window. PowerWash Simulator makes attention restorative by visibly removing a discrepancy. Unpacking makes a placement rule reveal something about a relationship. A possession with no suitable place can say more than a paragraph of exposition.

**Test.** Give the same sorting task a quota, a voluntary completion meter and a constrained personal space. Ask what the player remembers afterward. Speed, restoration and interpretation are different outcomes. A timer that helps the first can damage the other two.

### D14. Attach growth to a decision the player still makes

C26 at 01:22:02 through C28 at 01:25:41 and C38 at 02:05:38. Wizardry (G379), Dragon Quest (G386), Diablo II (G400), Dark Souls: Remastered (G396), Cookie Clicker (G531).

A party roster makes growth a question of who covers a weakness. A single hero makes the decision to venture farther easy to read. Loot in Diablo II can make a previously unattractive skill worth building around. In Dark Souls the resource needed for growth can be at risk on the way back. Cookie Clicker lets one investment automate a task the player has already performed. Each works when the next purchase changes what the player pays attention to.

**Test.** After an upgrade, ask what the player will do differently on the next encounter or production cycle. If the answer is consistently “the same thing for less time”, check whether anticipation alone sustains interest once the next price rises.

## Exploration and story

### D15. Replace a puzzle with another consequential action

C29 at 01:31:13 through C32 at 01:39:37. Zork (G409), The Secret of Monkey Island (G413), Phoenix Wright (G424), The Walking Dead (G437), Firewatch (G441, 89%), Before Your Eyes (G443).

A parser asks the player to invent an action. Pointing at visible objects reduces the search for vocabulary. A courtroom makes selecting evidence meaningful by attaching it to a specific claim. The Walking Dead makes hesitation part of a social answer. Firewatch lets the player decide what to share while moving. Before Your Eyes uses an involuntary blink to take a memory away. The less often players act, the more the timing and meaning of each action matter.

**Test.** Replace a pivotal choice with automatic playback for a comparison group. Ask each group which consequence they felt responsible for and why. Equivalent answers would weaken the case for that interaction.

### D16. Let the player bring the key back in their head

C09 at 00:27:04, C33 at 01:42:10 and C35 at 01:53:19. Metroid (G164), Hollow Knight (G497, 97%), Outer Wilds (G488, 95%), Tunic (G559, 91%).

Metroid leaves a physical question in the map. The player remembers a gap and later acquires a way through it. Outer Wilds can leave the route physically open from the beginning. A clue changes when or where a player thinks to go. Tunic puts information in fragments of an illustrated manual, so finding a page can make a familiar control or landmark newly useful. The key difference is what a knowledgeable player can do in a fresh save.

**Test.** Give one group the clue without changing inventory and another the ability without the clue. Ask both to revisit the obstacle. If neither can act, inspect whether the player forgot the location, misunderstood the rule or still lacks a required item. Each calls for a different fix.

### D17. Make a deduction survive a lucky guess

C30 at 01:34:24, C35 at 01:53:19 and C43 at 02:13:40. Return of the Obra Dinn (G485, 96%), The Case of the Golden Idol (G486), Her Story (G561, 88%), Chants of Sennaar (G494).

Obra Dinn lets a uniform, a name and a position in a scene support one another. Confirming several identities together limits the information a single random guess provides. Golden Idol asks the player to explain a relationship between people, actions and objects. Her Story makes a word learned from a clip the means of finding another clip. Chants of Sennaar makes a plausible translation earn its keep in a second context.

**Test.** Ask for the clue that ruled out the nearest alternative. Then remove one clue and replay with new participants. Watch for a shift from corroboration to cycling answers. Delayed confirmation can prevent guessing, but too much delay leaves a correct inference with no useful feedback.

### D18. Give each activity a consequence elsewhere

C33 at 01:42:10, C34 at 01:46:47 and C35 at 01:53:19. The Legend of Zelda (G452), Grand Theft Auto III (G458), Metroid Prime (G471), Prince of Persia: The Lost Crown (G563).

An action adventure can combine many verbs and still feel like one game. A dungeon item changes combat and opens an overworld path. A vehicle chosen before a chase affects the escape. A scan can explain a mechanism the player will soon operate. A movement power can create an attack angle and a new return route. The video also describes changes in distribution. A rise in the number of hybrids can reflect which projects reached players, independently of the quality of any one design.

**Test.** Remove the reward from a side activity and ask whether doing it still changes a later decision. If the only connection was currency, try carrying forward a route, ally, tool or piece of information instead.

## Runs, risk and cooperation

### D19. Change what death costs

C36 at 01:57:43 and C37 at 02:01:23. Resident Evil (G504), Amnesia: The Dark Descent (G507), Spelunky (G550), FTL (G516, 95%), Rogue Legacy (G518).

Resident Evil turns a scarce round into a question about a hallway the player may need again. A game that removes fighting can make listening and hiding central, but frequent deaths risk turning fear into route rehearsal. Spelunky changes the next layout while retaining the rules, so a lesson about how objects interact travels to the next attempt. FTL lets the player pause a disaster and see how several earlier compromises converged. Rogue Legacy carries part of the reward into another heir.

**Test.** After a loss, ask for one decision the player intends to change. Compare a repeated layout, a new layout with familiar rules and a permanent upgrade. Record whether the player names a lesson, a memorised route or a purchase. Each supports a different reason to return.

### D20. Make refusing a reward interesting

C37 at 02:01:23. Ascension (N226), Slay the Spire (G523, 97%), Luck be a Landlord (G524), Balatro (G009, 98%), Vampire Survivors (G526, 98%).

Slay the Spire gives a card two prices. It costs energy when played and can displace a better draw even when never played. An incoming attack may make a modest defence card valuable before an ambitious combination is ready. Luck be a Landlord makes a weak symbol occupy a future slot under a rent deadline. Balatro lets a joker change the value of familiar hands, so a player may abandon the strongest conventional hand for a reliable scoring pattern. Vampire Survivors moves execution into steering. An upgrade changes which spaces will be safe to enter when attacks fire automatically.

**Test.** Offer the same reward in two different builds. Ask for a prediction before the choice, then inspect the next few draws or attack cycles. The design case is strongest when players can name why they picked it in one run and refused it in another. Universal acceptance suggests a power increase without a build decision.

### D21. Decide whether the expedition needs a deadline

C39 at 02:07:37 and C40 at 02:10:12. Minecraft (G008), Don’t Starve (G543, 96%), Subnautica (G544, 96%), The Long Dark (G545), Pacific Drive (G547).

Minecraft allows the shelter to become a personal project well beyond its immediate utility. Don’t Starve uses the coming night to give daytime errands an order. Subnautica places the return cost directly above the player. Every extra second spent investigating a wreck consumes the same oxygen needed to escape it. The Long Dark changes the calculation with weather and warmth. Pacific Drive ties preparation to a vehicle the player must bring home.

**Test.** Double the available expedition time for one group. Compare turnaround locations, equipment choices and abandoned discoveries. If only waiting time changes, the meter is upkeep. If players stop building staging points or planning routes, it was organising exploration.

### D22. Design for the conversation the game should produce

C42 at 02:12:39. Among Us (G556, 92%), Phasmophobia (G557, 94%), PEAK (G558, 95%).

Among Us gives people partial evidence and reasons to misrepresent it. Phasmophobia gives them partial evidence and a shared reason to reconcile it. PEAK gives friends unequal positions on a climb, so someone who has already succeeded can decide whether to spend supplies helping a stranded partner. The same incomplete information can produce an accusation, a joint theory or an offer of help.

**Test.** Give one group a shared automatic log and another only personal observations. Count voluntary questions, rescues and moments when one person has nothing useful to do. Keep an accessible non-voice channel in both versions. More speech alone is a poor target if it comes from fighting the interface.

## Reading notes

- The linked video and the creator’s companion credits establish the examples, sequence and historical argument. Chapter times above are starting points for comparison. A game can appear in several discussions.
- Nintendo’s *Iwata Asks*, *New Super Mario Bros. Wii*, volume 1, section 4, describes the design of the early mushroom encounter. It supports the teaching intent in D06.
- *Sparking Curiosity-Driven Exploration* from the GDC 2021 materials describes knowledge as the reward in Outer Wilds. It supports the distinction in D16. The proposed comparison groups are our own.
- The Steam figures describe the proportion of positive English user reviews displayed in a selected sample. They cannot distinguish the effect of mechanics from production quality, audience fit, price, expectations, performance, updates or other factors. The sample contains no matched unsuccessful control group.
