"""Generate a deterministic synthetic IPL-style player-season dataset.

All players and teams are fictional. This is demonstration data, not official IPL data.
Run: python3 src/01_generate_data.py
"""
from pathlib import Path
import csv

SEED = 20261215
ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
RAW.mkdir(parents=True, exist_ok=True)

TEAMS = [
    ("T01", "Mumbai Mariners"), ("T02", "Chennai Chargers"),
    ("T03", "Delhi Dynamos"), ("T04", "Bengaluru Blazers"),
    ("T05", "Kolkata Knights"), ("T06", "Hyderabad Hawks"),
    ("T07", "Punjab Panthers"), ("T08", "Rajasthan Royals"),
]
FIRST = ["Aarav", "Vihaan", "Aditya", "Arjun", "Kabir", "Reyansh", "Ishaan", "Advait",
         "Rudra", "Kian", "Dhruv", "Shaurya", "Vivaan", "Ayaan", "Ritvik", "Yuvaan"]
LAST = ["Mehta", "Iyer", "Sharma", "Reddy", "Kapoor", "Nair", "Malhotra", "Bose",
        "Desai", "Gill", "Menon", "Chawla", "Saxena", "Patel", "Rao", "Sethi"]
ROLES = ["Batter", "Batter", "All-rounder", "Bowler", "Bowler", "Wicketkeeper"]

class DeterministicRandom:
    """Small LCG whose output matches the checked-in CSV generation."""
    def __init__(self, seed):
        self.state = seed

    def random(self):
        self.state = (1664525 * self.state + 1013904223) % (2 ** 32)
        return self.state / (2 ** 32)

    def randint(self, low, high):
        return low + int(self.random() * (high - low + 1))

def build_rows():
    rng = DeterministicRandom(SEED)
    players = []
    for team_index, (team_id, team_name) in enumerate(TEAMS):
        for slot in range(12):
            number = team_index * 12 + slot + 1
            players.append({
                "player_id": f"P{number:03d}",
                "player_name": f"{FIRST[(team_index * 3 + slot) % len(FIRST)]} {LAST[(team_index * 5 + slot * 3) % len(LAST)]}",
                "team_id": team_id, "team_name": team_name,
                "role": ROLES[slot % len(ROLES)],
                "batting_hand": "Left" if slot % 2 else "Right",
                "bowling_style": ["Right-arm fast", "Right-arm spin", "Left-arm fast", "Leg spin"][slot % 4],
            })
    performances = []
    for season in range(2021, 2025):
        for player in players:
            matches = rng.randint(5, 14)
            innings = max(1, min(matches, matches - rng.randint(0, 2)))
            not_outs = rng.randint(0, min(innings - 1, 3))
            runs = rng.randint(0, max(80, innings * 55))
            balls = max(runs - rng.randint(0, int(runs * .45)), rng.randint(20, innings * 42))
            fours = min(balls // 2, runs // 7)
            sixes = min(balls // 3, max(0, runs - fours * 4) // 6)
            highest = min(99, max(0, rng.randint(runs // innings, min(120, max(30, runs)))))
            wickets = rng.randint(0, min(24, (matches * 14 + 9) // 10))
            balls_bowled = rng.randint(0, min(matches * 24, 240))
            conceded = rng.randint(balls_bowled * 5 // 6, balls_bowled * 8 // 5) if balls_bowled else 0
            performances.append({
                "season": season, "player_id": player["player_id"], "team_id": player["team_id"],
                "matches_played": matches, "innings_batted": innings, "not_outs": not_outs,
                "runs_scored": runs, "balls_faced": balls, "fours": fours, "sixes": sixes,
                "highest_score": highest, "fifties": runs // 150, "hundreds": runs // 500,
                "wickets": wickets, "balls_bowled": balls_bowled, "runs_conceded": conceded,
                "catches": rng.randint(0, matches),
                "stumpings": rng.randint(0, min(5, matches)) if player["role"] == "Wicketkeeper" else 0,
            })
    # Intentional raw-data defects: missing runs, inconsistent team case,
    # negative runs conceded, and one duplicate player-season record.
    performances[4]["runs_scored"] = ""
    performances[17]["team_id"] = "t02"
    performances[31]["runs_conceded"] = -12
    performances.append(dict(performances[0]))
    return players, performances

def write_csv(path, rows, fields):
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)

if __name__ == "__main__":
    players, performances = build_rows()
    write_csv(RAW / "teams.csv", [{"team_id": a, "team_name": b} for a, b in TEAMS],
              ["team_id", "team_name"])
    write_csv(RAW / "players.csv", players,
              ["player_id", "player_name", "team_id", "team_name", "role", "batting_hand", "bowling_style"])
    fields = ["season", "player_id", "team_id", "matches_played", "innings_batted", "not_outs",
              "runs_scored", "balls_faced", "fours", "sixes", "highest_score", "fifties", "hundreds",
              "wickets", "balls_bowled", "runs_conceded", "catches", "stumpings"]
    write_csv(RAW / "player_season_performance.csv", performances, fields)
    print(f"Generated {len(TEAMS)} teams, {len(players)} players, {len(performances)} player-season rows.")
