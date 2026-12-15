"""Clean raw synthetic IPL-style data with an auditable rule log."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW, CLEAN = ROOT / "data" / "raw", ROOT / "data" / "clean"
LOG = ROOT / "reports" / "data_quality_log.csv"

def main():
    CLEAN.mkdir(parents=True, exist_ok=True)
    teams = pd.read_csv(RAW / "teams.csv")
    players = pd.read_csv(RAW / "players.csv")
    perf = pd.read_csv(RAW / "player_season_performance.csv")
    log = []

    def record(issue, rule, count):
        log.append({"issue": issue, "rule_applied": rule, "rows_affected": int(count)})

    before = len(perf)
    perf = perf.drop_duplicates(["season", "player_id"], keep="first").copy()
    record("duplicate_player_season", "Keep the first row for each season/player_id key.", before - len(perf))

    canonical = set(teams["team_id"].astype(str))
    original_team = perf["team_id"].astype("string").str.strip()
    noncanonical_count = (~original_team.isin(canonical)).sum()
    perf["team_id"] = original_team.str.upper()
    record("noncanonical_team_id", "Trim whitespace and uppercase team IDs; unresolved IDs are retained for validation.", noncanonical_count)

    perf["runs_scored"] = pd.to_numeric(perf["runs_scored"], errors="coerce")
    missing_runs = perf["runs_scored"].isna()
    median_runs = int(perf.loc[~missing_runs, "runs_scored"].median())
    perf.loc[missing_runs, "runs_scored"] = median_runs
    record("missing_runs_scored", f"Impute missing runs_scored with dataset median ({median_runs}); source row remains represented.", missing_runs.sum())

    perf["runs_conceded"] = pd.to_numeric(perf["runs_conceded"], errors="coerce")
    invalid_conceded = perf["runs_conceded"].isna() | (perf["runs_conceded"] < 0)
    median_conceded = int(perf.loc[~invalid_conceded, "runs_conceded"].median())
    perf.loc[invalid_conceded, "runs_conceded"] = median_conceded
    record("invalid_runs_conceded", f"Replace missing/negative runs_conceded with valid-row median ({median_conceded}).", invalid_conceded.sum())

    numeric = [c for c in perf.columns if c not in {"player_id", "team_id"}]
    for column in numeric:
        perf[column] = pd.to_numeric(perf[column], errors="raise").astype("int64")

    # Referential checks are reported, not silently dropped.
    missing_players = ~perf["player_id"].isin(set(players["player_id"]))
    missing_teams = ~perf["team_id"].isin(canonical)
    record("unmatched_player_foreign_key", "Retain rows and report player IDs absent from the player dimension.", missing_players.sum())
    record("unmatched_team_foreign_key", "Retain rows and report team IDs absent from the team dimension.", missing_teams.sum())

    teams.to_csv(CLEAN / "teams.csv", index=False)
    players.to_csv(CLEAN / "players.csv", index=False)
    perf.to_csv(CLEAN / "player_season_performance.csv", index=False)
    pd.DataFrame(log).to_csv(LOG, index=False)
    print(f"Cleaned performance rows: {len(perf)}")
    print(f"Quality log: {LOG.relative_to(ROOT)}")
    print(pd.DataFrame(log).to_string(index=False))

if __name__ == "__main__":
    main()
