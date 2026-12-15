# Software Requirements Specification — IPL Player Performance Dashboard

## 1. Introduction

### 1.1 Purpose
This document specifies the requirements for an IPL player performance analytics project. The system will prepare cricket data, calculate batting and bowling statistics, store analytical tables in Oracle, and present results through Power BI.

### 1.2 Project scope
The initial release focuses on descriptive and comparative analysis of IPL players across available seasons. It is not a prediction or fantasy-cricket system.

## 2. Overall description

### 2.1 Intended users
- Cricket fans exploring player and season statistics.
- Students and evaluators reviewing an end-to-end analytics workflow.
- Analysts comparing batting and bowling performance.

### 2.2 Product perspective
The solution is an offline analytics pipeline and reporting project. Python handles data preparation and analysis, Oracle SQL/PLSQL provides relational storage and query capability, and Power BI provides interactive reporting.

### 2.3 Assumptions
- A public IPL dataset with sufficient match and delivery detail will be selected.
- Source fields and licence terms will be inspected before processing.
- Metric definitions will follow documented cricket scoring rules and available source fields.
- Power BI Desktop will be available in a compatible Windows environment for authoring the PBIX report.

### 2.4 Constraints
- Missing source fields must not be fabricated.
- Career or season statistics may be incomplete if the source omits matches or seasons.
- Batting average requires dismissal counts; not-out innings must not be treated as dismissals.
- Strike rate and economy require correct legal-ball counts; wides and no-balls do not count as legal deliveries.
- External reference statistics must be compared only when season, scope, and definitions match.

## 3. Functional requirements

| ID | Requirement | Priority |
|---|---|---|
| FR1 | The pipeline shall load the selected raw IPL datasets from a documented location. | High |
| FR2 | The pipeline shall profile missing values, duplicates, invalid values, and inconsistent labels. | High |
| FR3 | The cleaning process shall record each applied rule and the number of affected rows. | High |
| FR4 | The system shall preserve source data and write processed data to a separate clean-data location. | High |
| FR5 | The system shall calculate player batting metrics supported by source fields. | High |
| FR6 | The system shall calculate player bowling metrics supported by source fields. | High |
| FR7 | The system shall produce career-level and season-level player summaries. | High |
| FR8 | The Oracle schema shall represent players, teams, matches/seasons, and batting/bowling facts at documented grains. | High |
| FR9 | The loader shall insert dimensions before dependent fact records and report load outcomes. | Medium |
| FR10 | SQL queries shall answer the approved player-ranking and comparison questions. | High |
| FR11 | The Power BI report shall provide an IPL overview page with summary KPIs and season filtering. | High |
| FR12 | The Power BI report shall provide player-level performance analysis. | High |
| FR13 | The Power BI report shall allow comparison of selected players using comparable metrics and periods. | High |
| FR14 | The project shall validate calculated statistics against independent reference figures where definitions match. | High |
| FR15 | The project shall document data sources, licence/attribution, assumptions, limitations, and execution steps. | High |

## 4. Non-functional requirements

| ID | Requirement | Measurement / acceptance method |
|---|---|---|
| NFR1 | Reproducibility | Running the documented pipeline on the same input and configuration produces the same cleaned outputs and metrics. |
| NFR2 | Data traceability | Every cleaning rule is recorded with issue, rule, and affected-row count. |
| NFR3 | Data integrity | Primary/foreign-key checks and duplicate-key tests pass for the designed model. |
| NFR4 | Metric correctness | Hand-calculated test cases and independent reference comparisons agree within documented rounding rules. |
| NFR5 | Maintainability | Scripts are separated by pipeline responsibility and include clear names and usage notes. |
| NFR6 | Security | Database credentials are supplied through environment variables and are not committed to Git. |
| NFR7 | Usability | Dashboard filters and comparison controls are labelled and behave consistently across report pages. |
| NFR8 | Performance | The dashboard and scripts are tested on the selected dataset; measured execution/load times are recorded rather than assumed. |

## 5. Data requirements

The final schema depends on the selected dataset. The expected logical entities are:
- Player
- Team
- Match
- Season / Date
- Venue, if supplied
- Batting performance fact
- Bowling performance fact

The delivery-level source should retain match, innings, batting team, bowling team, striker, non-striker, bowler, batter runs, extras, dismissal information, and delivery legality fields when provided. Exact column names and types will be recorded in the data dictionary after source inspection.

## 6. Acceptance criteria

1. The source dataset and its licence/attribution are documented.
2. Raw data is retained separately from cleaned data.
3. Cleaning rules and affected-row counts are generated.
4. Batting and bowling metrics have documented formulas and edge-case handling.
5. Oracle tables enforce the designed keys and relationships.
6. SQL outputs reconcile with Python summaries for selected test cases.
7. The Power BI report contains overview, player analysis, and comparison views.
8. Filters update the relevant visuals and measures.
9. Validation of five selected players is documented using comparable reference statistics.
10. README instructions and automated tests are executed and their actual results recorded.
