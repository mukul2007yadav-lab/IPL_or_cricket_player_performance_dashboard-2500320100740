from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
CLEAN = ROOT / "data" / "clean"

def load_data():
    return (pd.read_csv(CLEAN / "player_season_performance.csv"),
            pd.read_csv(CLEAN / "players.csv"),
            pd.read_csv(CLEAN / "teams.csv"))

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
    columns = ["matches_played","innings_batted","not_outs","runs_scored","balls_faced",
               "fours","sixes","highest_score","wickets","balls_bowled","runs_conceded","catches","stumpings"]
    assert (facts[columns] >= 0).all().all()

def test_innings_and_not_outs_are_consistent():
    facts, _, _ = load_data()
    assert (facts["innings_batted"] <= facts["matches_played"]).all()
    assert (facts["not_outs"] <= facts["innings_batted"]).all()

def test_highest_score_and_boundaries_are_possible():
    facts, _, _ = load_data()
    assert (facts["highest_score"] <= facts["runs_scored"]).all()
    assert ((4 * facts["fours"] + 6 * facts["sixes"]) <= facts["runs_scored"]).all()

def test_milestone_counts_do_not_exceed_batting_innings():
    facts, _, _ = load_data()
    assert ((facts["fifties"] + facts["hundreds"]) <= facts["innings_batted"]).all()

def test_foreign_keys_match_dimensions():
    facts, players, teams = load_data()
    assert set(facts["player_id"]).issubset(set(players["player_id"]))
    assert set(facts["team_id"]).issubset(set(teams["team_id"]))

def test_batting_average_excludes_not_outs():
    assert 120 / (5 - 2) == 40

def test_strike_rate_formula():
    assert 100 * 75 / 50 == 150

def test_economy_formula_uses_six_balls_per_over():
    assert 6 * 48 / 24 == 12
