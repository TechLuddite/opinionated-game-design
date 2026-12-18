# Contributing to the guide

Start with a decision a player can make, a correction to a source or an observation from play. A small reproducible example is useful even if it contradicts the guide.

## Report a correction

Identify the entry by its B number or troubleshooting slug. Include the credited release, platform and a source locator such as a manual section, interview cue or revision and file. Describe what the reference shows and which sentence needs to change. Keep private contact details, player identities, recordings and third-party assets out of reports.

## Report a playtest

Describe the question before the result. State the starting situation, the single rule you changed, what stayed fixed and what players could choose. Record observations separately from explanations. Include the number of attempts, relevant input settings, counterexamples and what you would try next. Never infer player preference from completion time alone.

For example, a player who clears a gap after a prompt may have followed the prompt or understood how landing restores a dash. Change the landing height and remove the prompt before asking what they learned. This is a proposed test.

## Edit the data

1. Choose `designs.jsonl` for a prototype or `problems.jsonl` for troubleshooting. Keep existing identifiers stable. Start new entries as `unaudited`.
2. For a design, include the player decision, comparison, prototype and observation. Match each example to a credited release and study focus in `research/genre-atlas/games.csv`. Distinguish the proposed rule from the credited game.
3. For troubleshooting, give a symptom, possible cause, change, verification step, boundary and reference. Choose a category from `categories.json`.
4. Run the commands below from the repository root. Review the resulting Markdown changes with the data. Keep generated site files, local databases and editor state out of the change.

```sh
python3 -B tools/guides.py
python3 -B tools/guides.py --check
python3 -B tools/build_site.py
python3 -B tools/check_site.py
```

The guide generator preserves the introductions and the hand-written experiments above the genre tables. Edit the data for changes to entry text or generated tables. Search and link checks establish that entries can be found. Evidence and playtest results require separate review.
