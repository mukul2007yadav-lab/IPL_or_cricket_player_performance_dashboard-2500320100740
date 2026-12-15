-- Oracle analytical queries for the synthetic player-season dataset.
-- Career totals
-- Q1: Top run scorers
SELECT p.player_name, SUM(f.runs_scored) AS total_runs
FROM FACT_PLAYER_SEASON f JOIN DIM_PLAYER p ON p.player_id = f.player_id
GROUP BY p.player_name ORDER BY total_runs DESC FETCH FIRST 10 ROWS ONLY;

-- Q2: Top wicket takers
SELECT p.player_name, SUM(f.wickets) AS total_wickets
FROM FACT_PLAYER_SEASON f JOIN DIM_PLAYER p ON p.player_id = f.player_id
GROUP BY p.player_name ORDER BY total_wickets DESC FETCH FIRST 10 ROWS ONLY;

-- Q3: Batting average, excluding not-out innings from dismissals
SELECT p.player_name,
       SUM(f.runs_scored) / NULLIF(SUM(f.innings_batted - f.not_outs), 0) AS batting_average
FROM FACT_PLAYER_SEASON f JOIN DIM_PLAYER p ON p.player_id = f.player_id
GROUP BY p.player_name
HAVING SUM(f.innings_batted - f.not_outs) > 0
ORDER BY batting_average DESC;

-- Q4: Strike rate; require at least 100 balls faced
SELECT p.player_name, 100 * SUM(f.runs_scored) / NULLIF(SUM(f.balls_faced), 0) AS strike_rate
FROM FACT_PLAYER_SEASON f JOIN DIM_PLAYER p ON p.player_id = f.player_id
GROUP BY p.player_name HAVING SUM(f.balls_faced) >= 100
ORDER BY strike_rate DESC;

-- Q5: Bowling economy; require at least 60 balls bowled
SELECT p.player_name, 6 * SUM(f.runs_conceded) / NULLIF(SUM(f.balls_bowled), 0) AS economy_rate
FROM FACT_PLAYER_SEASON f JOIN DIM_PLAYER p ON p.player_id = f.player_id
GROUP BY p.player_name HAVING SUM(f.balls_bowled) >= 60
ORDER BY economy_rate;

-- Q6: Season-wise top five run scorers
SELECT season_year, player_name, total_runs, season_rank
FROM (
    SELECT f.season_year, p.player_name, SUM(f.runs_scored) total_runs,
           DENSE_RANK() OVER (PARTITION BY f.season_year ORDER BY SUM(f.runs_scored) DESC) season_rank
    FROM FACT_PLAYER_SEASON f JOIN DIM_PLAYER p ON p.player_id=f.player_id
    GROUP BY f.season_year, p.player_name
) WHERE season_rank <= 5 ORDER BY season_year, season_rank;

-- Q7: Player season trend (replace P001 with a selected player ID)
SELECT f.season_year, p.player_name, f.runs_scored, f.wickets,
       100 * f.runs_scored / NULLIF(f.balls_faced, 0) strike_rate
FROM FACT_PLAYER_SEASON f JOIN DIM_PLAYER p ON p.player_id=f.player_id
WHERE f.player_id = 'P001' ORDER BY f.season_year;

-- Q8: Team totals by season
SELECT t.team_name, f.season_year, SUM(f.runs_scored) runs, SUM(f.wickets) wickets
FROM FACT_PLAYER_SEASON f JOIN DIM_TEAM t ON t.team_id=f.team_id
GROUP BY t.team_name, f.season_year ORDER BY f.season_year, runs DESC;

-- Q9: All-rounder contribution
SELECT p.player_name, SUM(f.runs_scored) runs, SUM(f.wickets) wickets
FROM FACT_PLAYER_SEASON f JOIN DIM_PLAYER p ON p.player_id=f.player_id
WHERE p.role='All-rounder' GROUP BY p.player_name
ORDER BY SUM(f.runs_scored) DESC, SUM(f.wickets) DESC;

-- Q10: Compare two players over the same selected seasons (edit IDs as needed)
SELECT p.player_name, SUM(f.runs_scored) runs,
       SUM(f.runs_scored) / NULLIF(SUM(f.innings_batted-f.not_outs),0) batting_average,
       100*SUM(f.runs_scored)/NULLIF(SUM(f.balls_faced),0) strike_rate,
       SUM(f.wickets) wickets,
       6*SUM(f.runs_conceded)/NULLIF(SUM(f.balls_bowled),0) economy_rate
FROM FACT_PLAYER_SEASON f JOIN DIM_PLAYER p ON p.player_id=f.player_id
WHERE f.player_id IN ('P001','P002')
GROUP BY p.player_name ORDER BY p.player_name;
