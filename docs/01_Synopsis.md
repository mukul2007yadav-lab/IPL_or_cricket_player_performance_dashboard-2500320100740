# Project Synopsis — IPL Player Performance Dashboard

## Problem

IPL match records contain detailed batting and bowling events across seasons, but raw delivery-level data is difficult to use directly for player comparison and trend analysis. This project will build a reproducible analytics pipeline and an interactive dashboard to evaluate player performance across IPL seasons using Python, Oracle SQL/PLSQL, and Power BI.

## Objectives

1. Inspect, clean, and document quality issues in the selected IPL data.
2. Derive batting metrics with explicit treatment of innings, dismissals, not-outs, extras, and legal balls.
3. Derive bowling metrics using valid wicket and legal-delivery definitions.
4. Present season-wise rankings, player profiles, and player comparisons in Power BI.

## Scope

### In scope
- IPL match and ball-by-ball data analysis.
- Player-level and season-level batting/bowling summaries.
- Python/Pandas cleaning and metric calculations.
- Oracle relational schema, loading, SQL analysis, and selected PL/SQL logic where useful.
- Power BI report with overview, player analysis, and comparison pages.
- Data-quality reporting and validation against independent published statistics where comparable.

### Out of scope
- Predicting future player performance.
- Fantasy-cricket recommendations.
- Auction-price or player valuation modelling.
- Claiming official IPL/BCCI endorsement.

## Data source

The preferred source is Cricsheet's IPL ball-by-ball match data, subject to confirming the exact download, available seasons, fields, and current licence terms before ingestion. Cricsheet publishes structured match data and documents its formats and licensing. The selected files and source attribution will be recorded in `docs/03_Data_Source.md`. No raw dataset has been downloaded or committed at this stage.

## Tools

- Python, Pandas, NumPy
- Jupyter Notebook
- Oracle SQL and PL/SQL
- Power BI and DAX
- Git and GitHub

## Deliverables

- Project definition, synopsis, and SRS.
- Source documentation and data dictionary.
- Raw and cleaned data with quality logs.
- Python cleaning, analysis, and validation scripts.
- Oracle schema, loader, and analytical queries.
- Jupyter analysis notebook.
- Power BI model documentation, DAX measures, and report.
- Tests, final report, README, and viva preparation.

## Six-week plan

| Week | Planned work | Exit evidence |
|---|---|---|
| 1 | Define requirements; select and inspect dataset; document schema and licence | Approved scope, source notes, initial data profile |
| 2 | Data-quality assessment and cleaning pipeline | Reproducible clean files and issue log |
| 3 | Cricket metric definitions, Python analysis, and notebook | Calculated batting/bowling summaries and charts |
| 4 | Oracle schema, loading process, and SQL analysis | Populated relational model and reconciled query results |
| 5 | Power BI model, DAX, and dashboard pages | Interactive report with documented filters and measures |
| 6 | Validation, testing, documentation, and final review | Test evidence, final report, README, and demo |

## Expected outcome

A documented and reproducible IPL player analytics project that converts delivery-level records into validated player and season summaries, with SQL-based analysis and an interactive Power BI dashboard. Final numerical findings will be reported only after the selected dataset has been processed and validated.
