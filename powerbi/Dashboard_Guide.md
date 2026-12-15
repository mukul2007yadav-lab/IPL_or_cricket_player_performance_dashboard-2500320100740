# Power BI Dashboard Guide

## Data model setup

1. Open Power BI Desktop in a Windows environment.
2. Select **Get Data → Text/CSV** and load the three files from `data/clean/`: teams, players, and player_season_performance.
3. Rename tables to `DIM_TEAM`, `DIM_PLAYER`, and `FACT_PLAYER_SEASON`. Load a season dimension by using Power Query to reference distinct season values from the fact table, then rename it `DIM_SEASON`.
4. Create relationships:
   - `DIM_TEAM[team_id]` 1:* `FACT_PLAYER_SEASON[team_id]`
   - `DIM_PLAYER[player_id]` 1:* `FACT_PLAYER_SEASON[player_id]`
   - `DIM_SEASON[season_year]` 1:* `FACT_PLAYER_SEASON[season]`
5. Set cross-filter direction to **Single**, from each dimension to the fact table.
6. Hide technical key columns from report view where appropriate.
7. Add the measures from `measures.dax`.

## Page 1 — IPL Overview

**Question:** What does overall player performance look like across the selected synthetic seasons?

- KPI cards: Total Runs, Total Wickets, Total Matches Played.
- Bar chart: Top 10 run scorers.
- Bar chart: Top 10 wicket takers.
- Line chart: Total runs by season.
- Slicers: Season, Team, Role.

## Page 2 — Player Analysis

**Question:** How did a selected player perform across seasons?

- Player slicer/search.
- Cards: runs, batting average, strike rate, wickets, economy rate.
- Line chart: runs and wickets by season.
- Table: season, matches, runs, average, strike rate, wickets, economy.
- Slicers: Player, Season.

## Page 3 — Player Comparison

**Question:** How do selected players compare over the same selected seasons?

- Two player slicers (use duplicate player dimensions or disconnected selector tables for independent selections).
- Clustered bar charts: runs and wickets.
- Table: average, strike rate, bowling average, economy, bowling strike rate.
- Keep the same season filter for both players to make comparisons fair.

## Design guidance

- Use consistent typography and restrained colours.
- Label all statistics as synthetic/demo data in a visible subtitle.
- Show units and denominators in tooltips.
- Use minimum-volume thresholds when ranking strike rate or economy.
- Avoid comparing batting-only players on bowling metrics when they have no bowling sample.

## Limitation

A PBIX file cannot be authored or validated in this repository workflow. The DAX and model instructions are provided, but the final interactive report must be assembled and tested in Power BI Desktop on Windows. Do not describe a PBIX as completed until that has happened.
