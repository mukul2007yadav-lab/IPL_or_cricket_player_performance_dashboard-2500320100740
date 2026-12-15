"""Load cleaned CSVs into Oracle. Requires python-oracledb and ORACLE_* env vars."""
from pathlib import Path
import csv
import os
import oracledb

ROOT = Path(__file__).resolve().parents[1]
CLEAN = ROOT / "data" / "clean"

def read_rows(name):
    with (CLEAN / name).open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))

def main():
    required = ["ORACLE_USER", "ORACLE_PASSWORD", "ORACLE_DSN"]
    missing = [key for key in required if not os.getenv(key)]
    if missing:
        raise SystemExit("Missing environment variables: " + ", ".join(missing))

    teams = read_rows("teams.csv")
    players = read_rows("players.csv")
    facts = read_rows("player_season_performance.csv")
    seasons = sorted({int(row["season"]) for row in facts})

    with oracledb.connect(user=os.environ["ORACLE_USER"],
                          password=os.environ["ORACLE_PASSWORD"],
                          dsn=os.environ["ORACLE_DSN"]) as connection:
        with connection.cursor() as cur:
            cur.executemany("""
                MERGE INTO DIM_TEAM d USING (SELECT :1 team_id, :2 team_name FROM dual) s
                ON (d.team_id = s.team_id)
                WHEN MATCHED THEN UPDATE SET d.team_name = s.team_name
                WHEN NOT MATCHED THEN INSERT (team_id, team_name) VALUES (s.team_id, s.team_name)
            """, [(r["team_id"], r["team_name"]) for r in teams])
            cur.executemany("""
                MERGE INTO DIM_PLAYER d USING
                (SELECT :1 player_id, :2 player_name, :3 team_id, :4 role,
                        :5 batting_hand, :6 bowling_style FROM dual) s
                ON (d.player_id = s.player_id)
                WHEN MATCHED THEN UPDATE SET d.player_name=s.player_name, d.team_id=s.team_id,
                    d.role=s.role, d.batting_hand=s.batting_hand, d.bowling_style=s.bowling_style
                WHEN NOT MATCHED THEN INSERT
                    (player_id,player_name,team_id,role,batting_hand,bowling_style)
                    VALUES (s.player_id,s.player_name,s.team_id,s.role,s.batting_hand,s.bowling_style)
            """, [(r["player_id"], r["player_name"], r["team_id"], r["role"],
                   r["batting_hand"], r["bowling_style"]) for r in players])
            cur.executemany("""
                MERGE INTO DIM_SEASON d USING (SELECT :1 season_year FROM dual) s
                ON (d.season_year = s.season_year)
                WHEN NOT MATCHED THEN INSERT (season_year) VALUES (s.season_year)
            """, [(year,) for year in seasons])

            # Facts are fully replaced so rerunning the loader cannot duplicate them.
            cur.execute("DELETE FROM FACT_PLAYER_SEASON")
            fact_sql = """
                INSERT INTO FACT_PLAYER_SEASON (
                    season_year, player_id, team_id, matches_played, innings_batted, not_outs,
                    runs_scored, balls_faced, fours, sixes, highest_score, fifties, hundreds,
                    wickets, balls_bowled, runs_conceded, catches, stumpings
                ) VALUES (
                    :1,:2,:3,:4,:5,:6,:7,:8,:9,:10,:11,:12,:13,:14,:15,:16,:17,:18
                )
            """
            fact_rows = [(
                int(r["season"]), r["player_id"], r["team_id"], int(r["matches_played"]),
                int(r["innings_batted"]), int(r["not_outs"]), int(r["runs_scored"]),
                int(r["balls_faced"]), int(r["fours"]), int(r["sixes"]), int(r["highest_score"]),
                int(r["fifties"]), int(r["hundreds"]), int(r["wickets"]), int(r["balls_bowled"]),
                int(r["runs_conceded"]), int(r["catches"]), int(r["stumpings"])
            ) for r in facts]
            cur.executemany(fact_sql, fact_rows)
        connection.commit()
    print(f"Loaded {len(teams)} teams, {len(players)} players, {len(facts)} player-season rows.")

if __name__ == "__main__":
    main()
