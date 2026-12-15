from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
CLEAN = ROOT / "data" / "clean"

def load_data():
    facts = pd.read_csv(CLEAN / "player_season_performance.csv")
    players = pd.read_csv(CLEAN / "players.csv")
    teams = pd.read_csv(CLEAN / "teams.csv")
    return facts, players, teams

def test_player_season_key_is_unique():
    facts, _, _ = load_data()
    assert not facts.duplicated(["season", "player_id"]).any()

def test_required_fields_are_present():
    facts, players, teams = load_data()
    assert not facts[["season", "player_id", "team_id", "runs_scored", "wickets"]].isna().any().any()
    assert not players[["player_id", "player_name", "team_id"]].isna().any().any()
    assert not teams[["team_id", "team_name"]].isna().any().any()

def test_numeric_values_are_nonnegative():
    facts, _, _ = load_data()
    columns = ["matches_played", "innings_batted", "not_outs", "runs_scored",
               "balls_faced", "fours", "sixes", "wickets", "balls_bowled",
               "runs_conceded", "catches", "stumpings"]
    assert (facts[columns] >= 0).all().all()

def test_innings_and_not_outs_are_consistent():
    facts, _, _ = load_data()
    assert (facts["innings_batted"] <= facts["matches_played"]).all()
    assert (facts["not_outs"] <= facts["innings_batted"]).all()

def test_foreign_keys_match_dimensions():
    facts, players, teams = load_data()
    assert set(facts["player_id"]).issubset(set(players["player_id"]))
    assert set(facts["team_id"]).issubset(set(teams["team_id"]))

def test_batting_average_excludes_not_outs():
    sample = pd.DataFrame({"runs_scored": [120], "innings_batted": [5], "not_outs": [2]})
    dismissals = sample["innings_batted"] - sample["not_outs"]
    average = sample["runs_scored"] / dismissals
    assert average.iloc[0] == 40

def test_strike_rate_formula():
    runs, balls = 75, 50
    assert 100 * runs / balls == 150

def test_economy_formula_uses_six_legal_balls_per_over():
    conceded, balls = 48, 24
    assert 6 * conceded / balls == 12
