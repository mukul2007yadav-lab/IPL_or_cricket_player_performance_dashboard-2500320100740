# Viva Preparation — IPL Player Performance Dashboard

1. What is the grain of the FACT_PLAYER_SEASON table?
2. Why are raw and cleaned datasets stored separately?
3. How does the fixed random seed make the dataset reproducible?
4. Why is a duplicate player-season key a data-quality issue?
5. Why is batting average calculated using innings minus not-outs?
6. Why should career strike rate be calculated from total runs and total balls rather than averaging season strike rates?
7. What is the difference between a primary key and a foreign key?
8. Why is a star schema useful for analytical reporting?
9. What does a LEFT JOIN preserve compared with an INNER JOIN?
10. What is the purpose of GROUP BY in an aggregate query?
11. How does DENSE_RANK differ from ROW_NUMBER?
12. Why does economy rate multiply runs conceded per ball by six?
13. Why are zero-denominator metrics left undefined?
14. What is the purpose of a Pandas data-quality log?
15. Why does the loader delete and reload the fact table?
16. What is a DAX measure, and how does it differ from a calculated column?
17. What does filter context mean in Power BI?
18. Why should player comparisons use the same season filter?
19. What limitations arise from using player-season aggregates instead of ball-by-ball data?
20. What would need to change before using this dashboard to make factual claims about real IPL players?

## Preparation advice

Be ready to explain the formulas, dataset grain, cleaning decisions, foreign-key relationships and synthetic-data limitation without reading from the README. Be honest that the dataset is generated and that a PBIX/Oracle execution must be demonstrated separately if not yet completed.
