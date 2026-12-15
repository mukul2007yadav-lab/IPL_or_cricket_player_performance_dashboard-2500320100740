# Dataset Source and Design

## Dataset decision

This repository uses a **synthetic IPL-style demonstration dataset** generated specifically for this project. It is not sourced from official IPL records and must not be presented as historical or factual player statistics.

This choice makes the project self-contained and reproducible without relying on an unverified third-party download or licence. All player names and franchise-style team names in the generated data are fictional.

## Coverage

- Seasons: 2021, 2022, 2023, 2024.
- Teams: 8 fictional teams.
- Players: 96 fictional players (12 per team).
- Player-season records: 384 valid records, plus one intentional duplicate in the raw file.
- Files: `teams.csv`, `players.csv`, and `player_season_performance.csv`.

## Data grain

Each row in `player_season_performance.csv` represents one player's aggregate performance for one season. It is **not ball-by-ball data** and does not contain individual deliveries or match-by-match innings. Therefore the project supports player-season comparisons and career totals, but not ball-level over-by-over analysis.

## Columns and synthetic assumptions

The performance file contains matches played, batting innings, not-outs, runs, balls faced, boundaries, highest score, fifties, hundreds, wickets, balls bowled, runs conceded, catches, and stumpings. These values are generated within plausible numeric ranges to exercise an analytics workflow; they do not recreate any real season or match.

The generated aggregate fields are suitable for demonstrating derived measures:
- Batting average = runs scored / (innings batted - not-outs), when dismissals are greater than zero.
- Strike rate = runs scored / balls faced × 100, when balls faced are greater than zero.
- Bowling average = runs conceded / wickets, when wickets are greater than zero.
- Economy rate = runs conceded / (balls bowled / 6), when balls bowled are greater than zero.
- Bowling strike rate = balls bowled / wickets, when wickets are greater than zero.

Because this is aggregate synthetic data, the project does not independently reconstruct legal deliveries, extras, or dismissal events. Those rules would be necessary for a real ball-by-ball source.

## Intentional data-quality defects

The raw performance CSV deliberately contains:
1. One missing `runs_scored` value.
2. One inconsistent lowercase `team_id`.
3. One negative `runs_conceded` value.
4. One duplicated player-season row.

The cleaning pipeline documents how these defects are resolved. The raw files remain unchanged.

## Reproducibility

Run:

```bash
python3 src/01_generate_data.py
```

The generator uses a fixed seed (20261215), so it produces the same synthetic data on each run.

## Appropriate use

Use the dataset for coursework demonstrations, testing, dashboard development, and explaining analytical methods. Do not cite its values as actual IPL statistics or use them to make claims about real players or teams.
