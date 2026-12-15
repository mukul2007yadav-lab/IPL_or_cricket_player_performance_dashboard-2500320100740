# IPL / Cricket Player Performance Dashboard

> **Dataset notice:** This repository contains a synthetic IPL-style demonstration dataset. Player names, team names and statistics are fictional. These values are not official IPL records and must not be represented as real-world player statistics.

## Project overview

This project demonstrates an end-to-end cricket analytics workflow using Python, Pandas, Oracle SQL/PLSQL and Power BI. It creates player-season batting and bowling summaries, documents data quality, calculates performance measures, and provides SQL and Power BI assets for ranking and comparing players.

## Dataset

- 8 fictional teams
- 96 fictional players
- Four seasons (2021–2024)
- 384 cleaned player-season records (385 raw records including one intentional duplicate)
- Raw files: `data/raw/`
- Cleaned files: `data/clean/`

The dataset is generated deterministically with seed `20261215`. Four intentional raw-data issues are included: a missing run value, inconsistent team-ID casing, a negative runs-conceded value and a duplicate player-season row. See [dataset notes](docs/03_Data_Source.md).

## Project features

- Reproducible synthetic dataset generator.
- Pandas data-quality assessment and cleaning log.
- Player-season and career batting/bowling metrics.
- Five saved chart-generation routines.
- Oracle star-schema DDL, data loader and ten analytical SQL queries.
- Jupyter analysis notebook.
- Power BI DAX measures and three-page dashboard design guide.
- Automated data validation tests.

## Repository structure

```text
data/
  raw/                 # reproducible source CSVs with intentional defects
  clean/               # cleaned CSVs used for analysis
src/
  01_generate_data.py
  02_data_quality_check.py
  03_clean_data.py
  04_load_oracle.py
  05_player_analysis.py
sql/
  01_schema.sql
  02_analysis_queries.sql
notebooks/
  IPL_Player_Analysis.ipynb
powerbi/
  measures.dax
  Dashboard_Guide.md
docs/
  00_Project_Definition.md
  01_Synopsis.md
  02_SRS.md
  03_Data_Source.md
  04_Data_Model.md
reports/
  data_quality_initial.csv
  data_quality_log.csv
tests/
  test_pipeline.py
```

## Setup and run

Python 3.10+ is recommended.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt

# Recreate raw synthetic CSVs
python src/01_generate_data.py

# Profile and clean the data
python src/02_data_quality_check.py
python src/03_clean_data.py

# Calculate career/season metrics and save charts
python src/05_player_analysis.py

# Run validation tests
pytest -q
```

The cleaning script writes cleaned CSVs to `data/clean/` and an auditable log to `reports/data_quality_log.csv`. The analysis script writes derived tables and charts under `reports/`. Pytest writes its actual PASS/FAIL summary to `reports/test_results.csv` when tests are run.

## Oracle SQL

1. Create an Oracle schema/user and set `ORACLE_USER`, `ORACLE_PASSWORD`, and `ORACLE_DSN` in your shell environment (see `.env.example`).
2. Execute `sql/01_schema.sql` using SQL Developer or SQL*Plus.
3. Run `python src/04_load_oracle.py`.
4. Execute queries from `sql/02_analysis_queries.sql`.

The loader replaces the fact table contents on each run to avoid duplicate fact rows. It upserts the dimensions.

## Power BI

Follow [powerbi/Dashboard_Guide.md](powerbi/Dashboard_Guide.md) and import the cleaned CSVs. DAX measures are in [powerbi/measures.dax](powerbi/measures.dax).

**The PBIX itself is not included.** It must be authored and tested in Power BI Desktop on Windows. The guide and DAX are implementation assets, not evidence that a PBIX has already been built.

## Metric definitions

- Batting average = total runs / (innings batted − not-outs).
- Strike rate = 100 × runs / balls faced.
- Bowling average = runs conceded / wickets.
- Economy rate = 6 × runs conceded / balls bowled.
- Bowling strike rate = balls bowled / wickets.

A metric is undefined when its denominator is zero. Career ratios are calculated from career totals, not by averaging season-level ratios.

## Synthetic-data demonstration results

Calculated from the committed cleaned CSVs:
- 91,331 total synthetic runs.
- 2,620 total synthetic wickets.
- Highest aggregate run total: Ayaan Chawla (1,808).
- Highest aggregate wicket total: Rudra Kapoor (54).

These are generator outputs only and are not IPL historical records. Season totals are documented in [the final report](docs/05_Final_Report.md).

## Limitations

- The source is aggregate player-season data, not match-level or ball-by-ball data.
- No genuine IPL player, franchise, match, or season performance is represented.
- Delivery legality, extras, dismissal types and over-by-over analysis cannot be reconstructed.
- Oracle loading requires an available Oracle database.
- Creating and validating the final PBIX requires Power BI Desktop on Windows.

## AI usage disclosure

AI assistance was used to help structure project documentation, code drafts, data-generation logic and analysis assets. The dataset is synthetic and generated by the included script. Review, run and understand all code before submitting or presenting the project.

## Licence and attribution

The generated dataset and project code are provided for educational demonstration. No official IPL data is redistributed. Do not imply affiliation with or endorsement by the IPL or BCCI.
