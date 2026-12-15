# Data Model

## Fact grain

`FACT_PLAYER_SEASON` has exactly one row per player per season (`season_year, player_id`). It stores additive season totals and counts. This grain is suitable for player-season trends and comparisons; it is not a match-level or delivery-level fact table.

## Dimensions

- `DIM_TEAM`: one row per fictional team.
- `DIM_PLAYER`: one row per fictional player, including role and playing style.
- `DIM_SEASON`: one row per season year.

## Fact table

`FACT_PLAYER_SEASON` stores matches, batting innings, not-outs, runs, balls faced, boundaries, highest score, milestone counts, wickets, balls bowled, runs conceded, catches, and stumpings.

## Relationships

- `DIM_PLAYER.player_id` 1 → many `FACT_PLAYER_SEASON.player_id`.
- `DIM_TEAM.team_id` 1 → many `FACT_PLAYER_SEASON.team_id`.
- `DIM_SEASON.season_year` 1 → many `FACT_PLAYER_SEASON.season_year`.

Use single-direction dimension-to-fact filtering in Power BI. The player dimension also carries a team attribute for this static synthetic dataset. If players can transfer between teams in a future real dataset, team membership should move to the fact grain or a player-team-season bridge.

## Metric definitions

- Batting average = runs / (innings - not-outs), null when dismissals are zero.
- Strike rate = 100 × runs / balls faced, null when balls faced are zero.
- Bowling average = runs conceded / wickets, null when wickets are zero.
- Economy = 6 × runs conceded / balls bowled, null when balls bowled are zero.
- Bowling strike rate = balls bowled / wickets, null when wickets are zero.

The data is synthetic and aggregated; it does not permit delivery-level recalculation of legal balls or dismissal rules.
