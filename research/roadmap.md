# Game design research roadmap

R1 through R6 are drafted as of 2026-12-17. All linked entries are `unaudited` and no proposed playtests have been run.

| ID | Status | Research area | First comparison |
| --- | --- | --- | --- |
| [R1](#r1) | Drafted (unaudited) | Difficulty curves, adaptive challenge and mastery | Fixed progression and optional practice |
| [R2](#r2) | Drafted (unaudited) | Sound, haptics and game feel | Timing cues across audio, visual and tactile channels |
| [R3](#r3) | Drafted (unaudited) | Matchmaking, social dynamics and grief prevention | Shared actions with and without consent |
| [R4](#r4) | Drafted (unaudited) | Extraction games, looter shooters and persistent worlds | What survives an unsuccessful expedition |
| [R5](#r5) | Drafted (unaudited) | Sports, tabletop and educational games | Transfer of learning across play formats |
| [R6](#r6) | Drafted (unaudited) | Ethical monetisation and long-term retention | Voluntary return and the cost of missing a session |

## How to track a pass

Keep each R number stable. When work starts, mark the row active and link the study under its heading. Identify the games, versions and source locators. Separate observed rules from design hypotheses. Include a counterexample, a playable comparison and an observation that would weaken the recommendation. Link any resulting B entries or troubleshooting slugs before marking a pass complete. Record unrun tests explicitly.

## R1

**When does help turn into independent mastery?** Start with [B107](../designs.md#b107) and [B114](../designs.md#b114). Compare a fixed difficulty curve, optional rehearsal and a slower approach offered after repeated misses. Keep the final test identical. Change the landing point and remove help. Record first unassisted success, chosen retries and the player's explanation of the rule. Faster assisted completion alone cannot establish transfer.

- Study: [R1 difficulty curves, adaptive challenge and mastery](studies/r1-difficulty-mastery.md)
- Designs: [B115](../designs.md#b115), [B116](../designs.md#b116), [B117](../designs.md#b117)
- Troubleshooting slugs: `disclose-adaptive-scaling`, `rehearse-at-real-tempo`, `combine-lessons-before-the-test`
- Status: Drafted (`unaudited`). All proposed playtests are unrun.

## R2

**Which cues let a player act in time?** Start with [B049](../designs.md#b049) and [B110](../designs.md#b110). Compare an incoming strike signalled by sound, motion or vibration with the same lead time. Offer combinations and independent controls. Ask when players committed to a response, which signal they used and whether the feedback remained comfortable. Distinguish perceived impact from timing accuracy.

- Study: [R2 sound, haptics and game feel](studies/r2-sound-haptics-feel.md)
- Designs: [B118](../designs.md#b118), [B119](../designs.md#b119), [B120](../designs.md#b120)
- Troubleshooting slugs: `align-cue-channels`, `clear-feedback-before-next-threat`, `distinguish-blocked-from-landed`
- Status: Drafted (`unaudited`). All proposed playtests are unrun.

## R3

**How can teammates help without taking control away?** Start with [B046](../designs.md#b046) and [B113](../designs.md#b113). Compare similar and mixed experience pairs in a rescue. Try an automatic pull and an offer the recipient can decline. Record accepted assists, unwanted moves, repeated interruptions and time spent waiting. Test deliberate obstruction only in a consenting playtest group.

- Study: [R3 matchmaking, social dynamics and grief prevention](studies/r3-matchmaking-social-grief.md)
- Designs: [B121](../designs.md#b121), [B122](../designs.md#b122), [B123](../designs.md#b123)
- Troubleshooting slugs: `let-allies-decline-displacement`, `place-late-joiners-safely`, `bound-ready-checks-and-kick-votes`
- Status: Drafted (`unaudited`). All proposed playtests are unrun.

## R4

**What makes leaving early a satisfying choice?** Start with [B039](../designs.md#b039) and [B087](../designs.md#b087). Compare carrying all loot at risk with banking one item before extraction. Keep enemy pressure fixed. Track voluntary departures, what players risk for one more room and whether accumulated gear changes the next expedition for a newcomer.

- Study: [R4 extraction games, looter shooters and persistent worlds](studies/r4-extraction-looter-persistence.md)
- Designs: [B124](../designs.md#b124), [B125](../designs.md#b125), [B126](../designs.md#b126)
- Troubleshooting slugs: `price-a-protected-reset`, `check-starter-buying-power`, `check-extraction-spawn-timing`
- Status: Drafted (`unaudited`). All proposed playtests are unrun.

## R5

**Which lessons survive a change of format?** Start with [B024](../designs.md#b024) and [B063](../designs.md#b063). Model a passing lane as a sports drill, a turn-based tabletop position and a teaching puzzle. Change the formation and remove prompts. Ask players to predict where space will open before they move. Score the prediction separately from execution.

- Study: [R5 sports, tabletop and educational games](studies/r5-sports-tabletop-educational.md)
- Designs: [B127](../designs.md#b127), [B128](../designs.md#b128), [B129](../designs.md#b129)
- Troubleshooting slugs: `separate-pass-errors`, `test-passing-without-arrows`, `settle-simultaneous-interceptions`
- Status: Drafted (`unaudited`). All proposed playtests are unrun.

## R6

**What brings players back when absence carries no penalty?** Start with [B082](../designs.md#b082) and [B104](../designs.md#b104). Use fictional prices and no real purchases. Compare an always-available cosmetic with a timed offer, then remove the deadline. Ask players to explain total cost, what they would miss by leaving and whether they would return without the offer. Track regret and perceived pressure separately from return visits.

- Study: [R6 ethical monetisation and long-term retention](studies/r6-ethical-monetisation-retention.md)
- Designs: [B130](../designs.md#b130), [B131](../designs.md#b131), [B132](../designs.md#b132)
- Troubleshooting slugs: `state-offer-totals-in-one-unit`, `stop-countdowns-on-returning-stock`, `count-visits-without-resetting-streaks`
- Status: Drafted (`unaudited`). All proposed playtests are unrun.
