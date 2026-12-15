# IPL / Cricket Player Performance Dashboard

## 1. Problem statement

The Indian Premier League (IPL) generates a large volume of match and player statistics across seasons. Raw scorecards and ball-by-ball records make it difficult to compare players consistently, identify seasonal trends, and evaluate batting and bowling performance together. This project will build a data analytics solution using Python, Oracle SQL/PLSQL, and Power BI to clean, analyse, and present IPL player performance through interactive dashboards.

## 2. Objectives

1. **Prepare reliable data:** inspect, clean, and validate the selected IPL datasets, documenting duplicate records, missing values, inconsistent labels, and unresolved quality issues.
2. **Analyse batting performance:** calculate and validate player-level batting measures, including total runs, innings, not-outs, batting average, strike rate, and highest score where source fields support them.
3. **Analyse bowling performance:** calculate and validate player-level bowling measures, including wickets, legal balls/overs, bowling average, economy rate, and bowling strike rate where source fields support them.
4. **Deliver an interactive dashboard:** build a Power BI report with season filters, player profiles, performer rankings, and player-to-player comparisons, backed by a documented Python and Oracle SQL/PLSQL workflow.

## 3. Analytical questions

1. Who are the leading run scorers and wicket takers across IPL seasons?
2. How does an individual player's batting performance change from season to season?
3. Which players combine a strong batting average with a high strike rate, subject to a minimum-innings or minimum-balls threshold?
4. Which bowlers perform best based on wickets and economy rate, subject to a minimum-overs threshold?
5. How do two selected players compare across batting and bowling measures over the same seasons or career period?

## 4. Intended users

- Cricket fans exploring IPL player statistics.
- Students demonstrating an end-to-end data analytics workflow.
- Analysts comparing player performance across seasons.

## 5. Initial KPIs

### Batting
- Total runs
- Innings batted
- Not-out innings
- Batting average
- Strike rate
- Highest individual score

### Bowling
- Wickets
- Legal balls bowled / overs
- Bowling average
- Economy rate
- Bowling strike rate

All metric definitions and denominators will be documented after inspecting the selected source data. In particular, not-outs must be excluded from the batting-average dismissal denominator, and wides/no-balls must be handled correctly when counting legal deliveries. Missing source information will not be fabricated.

## 6. Scope boundaries

**In scope**
- IPL player batting and bowling analysis.
- Career-level and season-level summaries.
- Player rankings and comparisons.
- Data cleaning, validation, SQL analysis, and Power BI reporting.

**Out of scope for the initial version**
- Predictive modelling of future player performance.
- Fantasy-cricket recommendations.
- Player valuation or auction-price prediction.
- Claims of official endorsement by the IPL or BCCI.

## 7. Technology stack

- Python and Pandas for data preparation and analysis.
- Jupyter Notebook for exploratory analysis.
- Oracle SQL and PL/SQL for relational storage and analytical queries.
- Power BI and DAX for interactive reporting.

## 8. Dataset decision

No dataset has been selected or downloaded yet. The source and licence will be recorded in a separate data-source document before any data is committed.
