# Opinionated Game Design

[![Opinionated Game Design field guide site](assets/readme/site.png)](https://techluddite.github.io/opinionated-game-design/)

Browse the [live field guide](https://techluddite.github.io/opinionated-game-design/) or start locally with [132 design prototypes](designs.md) organised around decisions players can make. Browse [by game](by-game.md) or [by genre and intersection](by-genre.md) to compare how a mechanic changes across genres. The [structured collection](designs.jsonl) keeps the player decision, comparison, prototype, observation and versioned game references together.

For example, [B002](designs.md#b002) asks which surface a player wants to touch next. Try restoring a dash on landing, then restore ammunition instead. Compare the routes players choose when a safe landing and a risky moving target are both available.

For a first playtest, try [B107](designs.md#b107). Remove the tutorial prompt and change the height of a platform. Ask what restored the dash. The answer helps distinguish memorising the first jump from learning when a dash becomes available again.

## Core knowledge sources

This guide builds on public game analysis, developer retrospectives, open-source games, manuals, wikis and design references. Third-party titles, videos, wikis, code and frameworks remain the work of their respective creators. No third-party code, artwork, footage or transcripts are redistributed in this repository.

| Source | Role in this repository |
| --- | --- |
| [Game Maker's Toolkit](https://gamemakerstoolkit.com/), [*The History of Every Video Game Genre*](https://www.youtube.com/watch?v=Dbgdi7BzMR0) by Mark Brown | Primary catalog source for [research/genre-atlas/](research/genre-atlas/README.md), defining the 563 credited releases (`G001` to `G563`), 239 narrated mentions (`N001` to `N239`), 43 chapter boundaries and 22 cross-genre comparisons (`D01` to `D22`) |
| [Ars Technica *War Stories*](https://arstechnica.com/video/series/war-stories/) | Developer retrospectives and transcripts for 29 game episodes (`W01` to `W33`) indexed in [war-stories.csv](research/genre-atlas/war-stories.csv) and [war-stories.md](research/genre-atlas/war-stories.md), grounding 39 troubleshooting entries |
| Open-source game wikis and manuals | Direct rule references from the [OpenTTD Wiki](https://wiki.openttd.org/en/Manual/Signals), [Endless Sky Wiki](https://github.com/endless-sky/endless-sky/wiki/CreatingMissions), [The Battle for Wesnoth User's Manual](https://www.wesnoth.org/manual/stable/manual.en.html), [Dungeon Crawl Stone Soup Manual](https://github.com/crawl/crawl/blob/master/crawl-ref/docs/crawl_manual.rst) and [Godot Engine Documentation](https://docs.godotengine.org/en/stable/) |
| 27 open-source game repositories on GitHub | Source code, commit history and issue reports backing the 77 revision-based entries and 92 verified GitHub URLs in [problems.jsonl](problems.jsonl) |
| Design frameworks and playtest references | [MDA: A Formal Approach to Game Design and Game Research](https://users.cs.northwestern.edu/~hunicke/MDA.pdf) by Robin Hunicke, Marc LeBlanc and Robert Zubek, [Red Blob Games](https://www.redblobgames.com/pathfinding/tower-defense/) by Amit Patel, [Game Accessibility Guidelines](https://gameaccessibilityguidelines.com/), [Machinations Documentation](https://machinations.io/docs/drains) and Games User Research by Steve Bromley |
| [Wikipedia](https://www.wikipedia.org/) (CC BY-SA 4.0) and [Steam](https://store.steampowered.com/) | Secondary encyclopedic index for per-game release history and bibliography lookup in the research method (no Wikipedia text is copied here), plus 27 comparable English Steam review percentages across 28 sampled titles in [reception.csv](research/genre-atlas/reception.csv) checked on 2026-12-17 |

The 27 public GitHub repositories referenced in [problems.jsonl](problems.jsonl) are `00-Evan/shattered-pixel-dungeon`, `angband/angband`, `Anuken/Mindustry`, `BrogueCE/BrogueCE`, `CleverRaven/Cataclysm-DDA`, `CorsixTH/CorsixTH`, `crawl/crawl`, `ddnet/ddnet`, `endless-sky/endless-sky`, `FreeCol/freecol`, `gabrielecirulli/2048`, `godotengine/godot-docs`, `ihhub/fheroes2`, `NetHack/NetHack`, `nianticlabs/metagame-balance`, `OpenRA/OpenRA`, `OpenTTD/OpenTTD`, `ppy/osu`, `space-wizards/space-station-14`, `SuperTux/supertux`, `supertuxkart/stk-code`, `The-Powder-Toy/The-Powder-Toy`, `thomaspark/flexboxfroggy`, `thomaspark/gridgarden`, `Warzone2100/warzone2100`, `wesnoth/wesnoth` and `yairm210/Unciv`.

## Troubleshooting an existing design

Use the separate troubleshooting collection when you have an observable problem. Each entry in `problems.jsonl` proposes a cause, a change to the rules or feedback, and a playtest that could disprove the diagnosis. Use `danger` to check where the advice breaks down.

For example, when players stop short of a destination, compare the movement preview with the committed route. Repeat with a unit exempt from forced stops. A mismatch on only the exempt unit points to an exception missing from one calculation. See `preview-forced-stops`.

## Read and build locally

The Markdown guides work directly in a checkout. The static site adds search by game, genre, mechanic or record ID. Both collections are research drafts. The design entries describe experiments you can try.

With Python 3.11 or newer, run these commands from the repository root.

```sh
python3 -B tools/build_site.py
python3 -B tools/check_site.py
python3 -m http.server 8000 --bind 127.0.0.1 --directory build/site
```

Open the local server on port 8000. The site needs no database, remote service or package installation. Its links also work under a GitHub Pages project path.

## Optional Opinionated AI pack

The pack build requires an Opinionated AI checkout and Python with SQLite FTS5. The [release notes](RELEASE.md) identify the tested revision. The guide and site work independently of that checkout.

```sh
python3 -B tools/build_pack.py --engine ../opinionated-ai
cli=build/pack/opinionated-game-design/scripts/opinionated-game-design-cli
"$cli" search "Celeste" --source skill
"$cli" skill designs B002
"$cli" search "jump" --source corpus
"$cli" get corpus:forgive-late-takeoff
```

The renderer generates one searchable companion skill with a section per design. Troubleshooting records retain their original slugs and audit fields. Both collections share the validated `upstream.db`. The generated pack stays under `build/pack`. Building it leaves installed skills and the registry unchanged.

## Design research

The [research roadmap](research/roadmap.md) tracks R1 through R6. Studies for R1 through R6 are drafted under [research/studies/](research/studies/) (`unaudited`, tests unrun). Each topic links to existing designs and proposes a first comparison.

The [genre atlas](research/genre-atlas/README.md) compares player decisions across genres. It includes a versioned game catalog, a genre index, reception data and tests for the design hypotheses.

The first atlas pass adds 45 hypotheses to the original 103 records. It draws on 29 [game interviews](research/genre-atlas/war-stories.csv) and covers all 22 [comparisons](research/genre-atlas/mechanics.md). Search `checked_against` for a study or episode ID. The interview accounts in `audit_note` describe what developers recall. The symptoms and tests describe situations to try in another game.

| Design question | Compare these records |
| --- | --- |
| Which uncertainty helps a deckbuilder? | `compare-enemy-intents` makes the immediate threat legible. `price-the-next-draw` keeps future draws uncertain. |
| Why did the player miss a jump? | `budget-chase-visibility` tests whether the player saw the obstacle in time. `forgive-late-takeoff` tests when a press still counts. |
| What makes a dive worth extending? | `track-a-living-target` gives the player a reason to stay. `reserve-the-return-trip` gives them a reason to leave. |

## Examples from the initial references

These games document rules in enough detail to derive a test with a contrasting case.

| Game | Design question | Records |
| --- | --- | --- |
| The Battle for Wesnoth | Can the player predict a commitment before making it? | `preview-forced-stops`, `preview-return-fire` |
| OpenTTD | What prevents a vehicle from using an empty route? | `junction-clearance`, `show-reservations` |
| Dungeon Crawl Stone Soup | When should automation stop, and what can a seed reproduce? | `stop-automation-at-risk`, `reproduce-generated-runs` |
| Endless Sky | Which decisions should change future offers? | `defer-mission`, `mission-abort` |
| osu! | Which timing errors earn the same grade, and when does practice continue? | `symmetric-hit-windows`, `practice-through-failure` |
| 2048 | Which moves spend a turn, and when can a tile merge again? | `ignore-no-op-moves`, `merge-once-per-turn` |
| Flexbox Froggy and Grid Garden | Which alternative solutions satisfy the stated goal? | `accept-equivalent-solutions` |

## Commit evidence

The 77 revision-based records identify a game repository by project name, a full commit SHA and a changed file in `checked_against`. Where an issue number appears, the report was also inspected. To review a record in a local checkout of the source game, run `git show COMMIT -- PATH` with its SHA and file path.

A revision establishes what changed. The player symptom, diagnosis and proposed test generalize that change to other games. Some revisions introduce a rule or a design preference. They do not establish a previous defect or the prevalence of the problem.

| Question | Compare these records |
| --- | --- |
| What can a player infer about a hidden opponent? | `refresh-light-before-detection`, `prevent-offscreen-discovery`, `hide-unseen-ambush-alerts` |
| Why does an automated delivery fail? | `fit-indivisible-cargo`, `avoid-futile-docking`, `wait-with-route-intact` |
| What survives a change of movement state? | `reset-bounce-gravity`, `bounded-boost-burst`, `stable-rescue-placement` |
| Which actions should affect other players? | `notify-each-resuming-player`, `cancel-stale-vote`, `scope-shared-damage` |

## Contributing

[How to contribute](CONTRIBUTING.md) covers corrections, playtest reports and new entries. Include the entry ID, the game version and what would change your conclusion.

## Evidence and review

The public references named in `checked_against` document mechanics or methods. The diagnoses, proposed changes and test cases are original hypotheses. No playtest results are implied. Record a counterexample when a different design goal changes the recommendation.

Across the 204 troubleshooting records in `problems.jsonl`, 42 are marked `ok` and 44 are marked `corrected` after a source-grounded three-provider committee review against primary upstream commits, code or official documentation (with verified URLs in `sources`), and 118 remain `unaudited` (17 pending primary source verification, 63 catalog or interview extrapolations, and 38 A/B playtest hypotheses and audits). All 132 design prototypes in `designs.jsonl` remain `unaudited`, with 26 refined during review. Every proposed playtest across all 336 entries remains unrun. The category keys in `categories.json` match the Opinionated AI importer.
