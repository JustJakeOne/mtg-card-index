# mtg-card-index

Public Commander card data for [DeckForge](https://github.com/JustJakeOne/DeckForge). Clients **download** this branch; they do not re-ingest Scryfall bulk or paginate Spellbook.

Published on branch [`data`](https://github.com/JustJakeOne/mtg-card-index/tree/data):

| File | Job | Cadence |
|---|---|---|
| `cards.csv.gz` | Refresh card index | daily |
| `printings.csv.gz` | Refresh card index | daily |
| `oracle_tags.csv.gz` | Refresh card index | daily |
| `game_changers.json` | Refresh card index | daily |
| `default_cards.jsonl.gz` | Refresh card index | daily |
| `combos.jsonl` | Refresh Spellbook combos | weekly |
| `MagicCompRules.txt` | Refresh Spellbook combos | weekly (no-op if unchanged) |
| `MagicTournamentRules.pdf` | Refresh Magic Tournament Rules | weekly (no-op if unchanged) |
| `BUILD_INFO.txt` | all refresh jobs | merged stamps |

`cards.csv` is one row per oracle card, including `oracle_text`. `default_cards.jsonl.gz` is Scryfall’s English printing catalog for that same day, including each printing’s current prices. Combos come from Commander Spellbook’s published dump (`json.commanderspellbook.com/variants.json.gz`), not from paginating `/variants/`.

`MagicTournamentRules.pdf` mirrors the English PDF linked from [Wizards Play Network’s Rules and Documentation page](https://wpn.wizards.com/en/rules-documents). Its refresh runs Mondays at 06:47 UTC and records the last published change as `tournament_rules_built_at` in `BUILD_INFO.txt`.

Raw URLs: `https://raw.githubusercontent.com/JustJakeOne/mtg-card-index/data/<file>`
