"""Calculate player metrics and save reproducible PNG charts from cleaned CSVs."""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
CLEAN = ROOT / "data" / "clean"
REPORTS = ROOT / "reports"
CHARTS = REPORTS / "charts"

def add_metrics(frame):
    out = frame.copy()
    dismissals = out["innings_batted"] - out["not_outs"]
    out["batting_average"] = out["runs_scored"].div(dismissals.where(dismissals > 0))
    out["strike_rate"] = 100 * out["runs_scored"].div(out["balls_faced"].where(out["balls_faced"] > 0))
    out["bowling_average"] = out["runs_conceded"].div(out["wickets"].where(out["wickets"] > 0))
    out["economy_rate"] = 6 * out["runs_conceded"].div(out["balls_bowled"].where(out["balls_bowled"] > 0))
    out["bowling_strike_rate"] = out["balls_bowled"].div(out["wickets"].where(out["wickets"] > 0))
    return out

def save_bar(data, label, value, title, filename, ascending=False):
    sample = data.sort_values(value, ascending=ascending).head(10)
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.barh(sample[label].astype(str), sample[value])
    ax.set_title(title)
    ax.set_xlabel(value.replace("_", " ").title())
    ax.set_ylabel(label.replace("_", " ").title())
    fig.tight_layout()
    fig.savefig(CHARTS / filename, dpi=150)
    plt.close(fig)

def main():
    REPORTS.mkdir(exist_ok=True)
    CHARTS.mkdir(parents=True, exist_ok=True)
    facts = pd.read_csv(CLEAN / "player_season_performance.csv")
    players = pd.read_csv(CLEAN / "players.csv")
    season = add_metrics(facts).merge(players[["player_id", "player_name", "team_name", "role"]],
                                      on="player_id", how="left", validate="many_to_one")
    season.to_csv(REPORTS / "player_season_metrics.csv", index=False)

    totals = facts.groupby("player_id", as_index=False).agg(
        matches_played=("matches_played", "sum"), innings_batted=("innings_batted", "sum"),
        not_outs=("not_outs", "sum"), runs_scored=("runs_scored", "sum"),
        balls_faced=("balls_faced", "sum"), highest_score=("highest_score", "max"),
        fifties=("fifties", "sum"), hundreds=("hundreds", "sum"),
        wickets=("wickets", "sum"), balls_bowled=("balls_bowled", "sum"),
        runs_conceded=("runs_conceded", "sum"), catches=("catches", "sum"),
        stumpings=("stumpings", "sum"))
    totals = add_metrics(totals).merge(players[["player_id", "player_name", "team_name", "role"]],
                                       on="player_id", how="left", validate="one_to_one")
    totals.to_csv(REPORTS / "career_player_metrics.csv", index=False)

    season_runs = facts.groupby("season", as_index=False)["runs_scored"].sum()
    season_runs.to_csv(REPORTS / "season_totals.csv", index=False)
    save_bar(totals, "player_name", "runs_scored", "Top 10 run scorers (synthetic data)", "top_run_scorers.png")
    save_bar(totals, "player_name", "wickets", "Top 10 wicket takers (synthetic data)", "top_wicket_takers.png")
    qualified_batters = totals[totals["balls_faced"] >= 100].dropna(subset=["strike_rate"])
    save_bar(qualified_batters, "player_name", "strike_rate", "Strike rate (minimum 100 balls)", "top_strike_rates.png")
    qualified_bowlers = totals[totals["balls_bowled"] >= 60].dropna(subset=["economy_rate"])
    save_bar(qualified_bowlers, "player_name", "economy_rate", "Economy rate (minimum 60 balls)", "best_economy_rates.png", ascending=True)

    fig, ax = plt.subplots(figsize=(9, 5))
    ax.plot(season_runs["season"], season_runs["runs_scored"], marker="o")
    ax.set_title("Aggregate runs by season (synthetic data)")
    ax.set_xlabel("Season")
    ax.set_ylabel("Runs")
    ax.set_xticks(season_runs["season"])
    fig.tight_layout()
    fig.savefig(CHARTS / "season_runs_trend.png", dpi=150)
    plt.close(fig)
    print(f"Saved career and season metrics plus charts under {REPORTS.relative_to(ROOT)}")

if __name__ == "__main__":
    main()
