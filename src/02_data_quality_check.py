"""Profile intentional and accidental quality issues in raw synthetic data."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
OUT = ROOT / "reports" / "data_quality_initial.csv"

def main():
    performance = pd.read_csv(RAW / "player_season_performance.csv")
    players = pd.read_csv(RAW / "players.csv")
    teams = pd.read_csv(RAW / "teams.csv")
    valid_team_ids = set(teams["team_id"].astype(str))
    rows = [
        ("missing_runs_scored", "Count null or blank runs_scored values", int(performance["runs_scored"].isna().sum())),
        ("duplicate_player_season", "Count rows beyond the first for (season, player_id)", int(performance.duplicated(["season", "player_id"]).sum())),
        ("negative_runs_conceded", "Count rows where runs_conceded is below zero", int((pd.to_numeric(performance["runs_conceded"], errors="coerce") < 0).sum())),
        ("noncanonical_team_id", "Count team IDs that do not match the teams dimension exactly", int((~performance["team_id"].astype(str).isin(valid_team_ids)).sum())),
        ("unknown_player_id", "Count performance rows with no matching player", int((~performance["player_id"].isin(set(players["player_id"]))).sum())),
    ]
    OUT.parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows, columns=["issue", "rule_applied", "rows_affected"]).to_csv(OUT, index=False)
    print(f"Wrote {OUT.relative_to(ROOT)}")
    print(pd.DataFrame(rows, columns=["issue", "rule_applied", "rows_affected"]).to_string(index=False))

if __name__ == "__main__":
    main()
