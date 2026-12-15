# Final Project Report — IPL Player Performance Dashboard

## Abstract

This project demonstrates a reproducible cricket player analytics workflow using a synthetic IPL-style dataset. Python and Pandas are used for data generation, quality assessment, cleaning and metric calculation. Oracle SQL provides a relational model and analytical queries, while Power BI assets define an interactive reporting design.

## Problem

Raw cricket statistics can be difficult to compare across players and seasons. This project demonstrates how structured player-season data can be cleaned, modelled and analysed to support batting and bowling comparisons.

## Data and cleaning

The dataset is synthetic and contains fictional players and teams across four seasons (2021–2024).

| Item | Value |
|---|---:|
| Fictional teams | 8 |
| Fictional players | 96 |
| Raw player-season rows | 385 |
| Clean player-season rows | 384 |
| Seasons | 4 |

Intentional raw issues include one missing runs value, one duplicate player-season key, one noncanonical team ID and one negative runs-conceded value. The cleaning pipeline imputes missing runs and invalid conceded runs using valid-row medians, uppercases team IDs and keeps the first duplicate key. Every rule is written to the quality log.

## Design

The logical model uses DIM_TEAM, DIM_PLAYER and DIM_SEASON dimensions with a FACT_PLAYER_SEASON table. The fact grain is one player per season. Oracle DDL, a Python loader and ten analytical SQL queries are included.

## Implementation

- Dataset generator: `src/01_generate_data.py`
- Quality profiling: `src/02_data_quality_check.py`
- Cleaning: `src/03_clean_data.py`
- Oracle loader: `src/04_load_oracle.py`
- Player metrics and charts: `src/05_player_analysis.py`
- Notebook: `notebooks/IPL_Player_Analysis.ipynb`
- Power BI DAX and report design: `powerbi/`

## Results

Calculated from the committed cleaned synthetic CSVs:

| Measure | Result |
|---|---:|
| Total runs | 91,331 |
| Total wickets | 2,620 |
| Top aggregate run scorer | Ayaan Chawla — 1,808 runs |
| Top aggregate wicket taker | Rudra Kapoor — 54 wickets |

Season run totals:

| Season | Synthetic runs |
|---|---:|
| 2021 | 25704 |
| 2022 | 24075 |
| 2023 | 20120 |
| 2024 | 21432 |

All values above are synthetic generator outputs, not official IPL statistics.

## Insights and recommendations

The generated data supports demonstrations of career totals, season trends, player rankings and batting/bowling comparisons. Any ranking of strike rate or economy should use a minimum-volume threshold. Ratios should be recalculated from aggregated numerators and denominators rather than averaging season ratios.

## Testing

Automated tests cover unique player-season keys, required fields, nonnegative measures, innings consistency, highest-score and boundary plausibility, foreign-key integrity, and sample metric formulas. Tests must be executed locally with `pytest -q`; no successful test run is claimed by this report.

## Limitations

The dataset is aggregate and synthetic. It does not contain real IPL records, match-level facts, delivery events, legal-ball flags or dismissal details. The Oracle scripts require a configured Oracle instance. The Power BI guide and DAX are supplied, but a PBIX has not been authored or validated in Power BI Desktop.

## Conclusion

The repository provides a reproducible foundation for demonstrating a full data analytics workflow. It should be presented explicitly as a synthetic IPL-style dashboard project. To make claims about actual IPL player performance, replace the demonstration dataset with a properly licensed, verified historical source and revalidate every metric.

## References

- Project-specific dataset generator and documentation in this repository.
- Oracle SQL scripts and Power BI modelling guide in this repository.
- No external historical IPL dataset is used.
