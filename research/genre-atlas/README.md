# Genre atlas

Start with [22 comparisons of player decisions](mechanics.md). Each follows a mechanic across several games, explains what the player gains or risks, and proposes a test that could challenge the explanation. Search the draft [corpus](../../problems.jsonl) by comparison ID such as `D09` or episode ID such as `W21` in `checked_against`. Each interview record separates the reported observation in `audit_note` from the proposed playtest in `verify`.

The source is Game Maker’s Toolkit, [The History of Every Video Game Genre](https://www.youtube.com/watch?v=Dbgdi7BzMR0), its English captions, the creator’s corrections in the description and the companion page titled *Sources and Credits: The History of Every Video Game Genre*. The credits section headed *Games Shown (In Order of First Appearance)* defines the coverage target.

The [War Stories study](war-stories.md) compares seven design decisions against firsthand development accounts. Its [episode register](war-stories.csv) maps 29 game interviews to the design comparisons and records four other archive entries separately.

## How to use the catalog

| File | Question it answers |
| --- | --- |
| [games.csv](games.csv) | Which version appears in the credits, and what specific interaction could a designer study? |
| [mentions.csv](mentions.csv) | Which other titles, series, mods, tabletop games or physical predecessors does the narration name? |
| [chapters.csv](chapters.csv) | Where do the 43 sections start and end? |
| [genres.csv](genres.csv) | Which player decision defines each label for this study, and which games carry it? |
| [intersections.csv](intersections.csv) | Which labels occur together, and which credited examples support each pairing? |
| [reception.csv](reception.csv) | How did English reviewers rate the selected games on Steam when checked on 2026-12-17? |

Filter the genre table by label, then follow the game IDs into the games table. For example, `mv` and `pin` meet in Yoku’s Island Express. Compare its use of a repeated shot with the return trip in Hollow Knight in D02. The same question about returning to a familiar place leads to the knowledge gates in D16.

### What the counts mean

- **563 credits, 559 distinct title strings.** G001 through G563 preserve the creator’s order. Ninja Gaiden, Contra, Tetris and The Portopia Serial Murder Case each have two different version entries. Editions with different titles remain separate. Years and platforms are as credited. Notes preserve selected corrections without silently changing the source. Check G066, G104, G164, G378 and G541 before using those names or years elsewhere.
- **239 additional references.** N001 through N239 locate named examples in the captions. A series, a mod and a specific release are different units. Some names are expanded from shorthand. A mention can refer to a family already represented in the credits. These rows cannot be added to the footage count to obtain a unique game count.
- **200 study labels.** The index includes 146 topics, 40 analytical subdivisions and 14 broader lenses, such as perspective or social format. These are editorial classifications. The video describes a separate historical sample of 9,902 games and roughly 130 genres and subgenres. Its underlying row-level dataset is outside this catalog. A chapter reference points to the relevant discussion, even when a label is our own refinement.
- **258 credits with multiple tags.** The 289 observed tag pairs include 42 parent and descendant pairs and 247 other combinations. A pair counts once per credit. Only explicit tags count. No ancestor is assigned automatically. A blank game list means no direct credited example was assigned to that tag. A tag can still have narrower examples, narrated references or a discussion in the conclusion.
- **27 comparable reception observations from 28 selected games.** Each is a displayed whole-game percentage with its English review count and app ID. The store returned no comparable summary for G507. No missing percentage is treated as zero. Selection favours games useful for comparisons, so the figures cannot rank genres.

### Reading the evidence

The credited release is a source fact. The mechanic column is a proposed study focus, sometimes one mode or a small portion of the game. It is not a claim that the narrator endorsed that interpretation. For instance, G331 includes a tower defence activity inside a Japanese RPG. G142 and G164 feature shooting, but the run-and-gun discussion at 00:44:04 distinguishes their emphasis on platforming or exploration.

The `sample_frame` field records selected visual checks rounded to the nearest second. Blank cells were not individually timed. The `caption_cue` field locates a subtitle containing a reference or the start of a multi-cue phrase. It need not be the first mention. The credited list excludes incidental box art unless the creator also credited that game. The full program was not checked frame by frame for every cover in every montage.

Tags and ID lists use a vertical bar as the separator. IDs are stable within this study. The source materials are not bundled. No game code, assets, footage, user reviews or transcript text are included. The classifications and tests have not been human reviewed or playtested.
