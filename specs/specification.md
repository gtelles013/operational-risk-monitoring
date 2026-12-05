# Operational Risk Monitoring Dashboard — Specification

## 1. Business Objective

Develop an interactive dashboard to support operational risk monitoring, management reporting and corrective action tracking within a fictional financial institution.

## 2. Project Scope

- Synthetic data generation using Python and NumPy.
- Data validation and exploratory analysis using Pandas.
- Data modelling and interactive reporting using Power BI.
- Documentation of findings and recommendations.

## 3. Data Requirements

- 6 departments.
- 1,000 operational risk incidents.
- 500 corrective actions.
- Reporting period: January to December 2025.
- Reference date: December 31, 2025.
- Reproducible data generation using random seed 42.

## 4. Business Rules

- Each incident must have a unique identifier.
- Each incident must reference a valid department.
- Each corrective action must reference a valid incident.
- Financial losses cannot be negative.
- Higher severity levels have higher simulated loss probabilities and loss ranges.
- Corrective actions cannot be created before their associated incidents.
- Incomplete actions past their deadlines must be classified as overdue.

## 5. Reporting Requirements

- Total operational incidents.
- Total financial losses.
- High and critical incident rate.
- Monthly incident trends.
- Incidents by department and risk category.
- Corrective action completion rate.
- Overdue corrective action rate.
- Interactive report filters.

## 6. Acceptance Criteria

- All primary keys are unique.
- All foreign keys reference existing records.
- Mandatory fields contain no missing values.
- Dates and financial values comply with business rules.
- Dashboard indicators match the validated source data.
- Report filters correctly update related visualisations.

## 7. Assumptions and Limitations

All data is synthetic and does not represent any real financial institution. Probability distributions and financial loss ranges are simulation assumptions, not empirical banking statistics.

Incident categories, departments, severity and incident status are generated independently. No real-world seasonality or causal relationships are inferred.

The specification was formalised after initial data generation and guides subsequent validation, analysis and reporting.

## Power BI Dashboard Implementation

### Data Model

The dashboard uses a relational data model composed of three tables:

- `departments`
- `incidents`
- `corrective_actions`

Relationships:

- `departments` → `incidents` (one-to-many)
- `incidents` → `corrective_actions` (one-to-many)

Both relationships use single-direction filtering.

### Key Performance and Risk Indicators

The following DAX measures were implemented:

| Measure | Purpose |
|---|---|
| Total Incidents | Monitor incident volume |
| Total Financial Loss | Quantify financial exposure |
| Average Financial Loss | Measure average loss per incident |
| High Risk Incidents | Count high and critical incidents |
| High Risk Rate | Monitor the proportion of high and critical incidents |
| Total Actions | Monitor corrective action volume |
| Overdue Actions | Identify overdue corrective actions |
| Overdue Action Rate | Monitor remediation delays |
| Completed Actions | Count completed corrective actions |
| Action Completion Rate | Monitor remediation progress |

### DAX Measure Definitions

#### Incident Monitoring

```dax
Total Incidents =
COUNTROWS(incidents)
```

```dax
Total Financial Loss =
SUM(incidents[financial_loss])
```

```dax
Average Financial Loss =
DIVIDE([Total Financial Loss], [Total Incidents], 0)
```

```dax
High Risk Incidents =
CALCULATE(
    [Total Incidents],
    incidents[severity] IN {"High", "Critical"}
)
```

```dax
High Risk Rate =
DIVIDE([High Risk Incidents], [Total Incidents], 0)
```

#### Corrective Action Monitoring

```dax
Total Actions =
COUNTROWS(corrective_actions)
```

```dax
Overdue Actions =
CALCULATE(
    [Total Actions],
    corrective_actions[action_status] = "Overdue"
)
```

```dax
Overdue Action Rate =
DIVIDE([Overdue Actions], [Total Actions], 0)
```

```dax
Completed Actions =
CALCULATE(
    [Total Actions],
    corrective_actions[action_status] = "Completed"
)
```

```dax
Action Completion Rate =
DIVIDE([Completed Actions], [Total Actions], 0)
```

Percentage-based measures are formatted as percentages in Power BI.

### DAX Calculated Columns

The following calculated columns support chronological month ordering and consistent English month labels.

```dax
Month Name =
FORMAT(incidents[incident_date], "MMM", "en-US")
```

```dax
Month Number =
MONTH(incidents[incident_date])
```

The `Month Name` column is sorted by `Month Number` to ensure chronological ordering from January to December.

### Dashboard Requirements

- Interactive department filtering.
- Dynamic KPI and KRI calculations.
- Financial loss analysis by department.
- Financial loss analysis by risk category.
- Monthly incident trend analysis.
- Corrective action monitoring by department and status.
- Chronological month ordering using DAX calculated columns.
- Full HD report canvas (1920 × 1080).

### Visual Design

The dashboard follows a consistent visual identity:

| Element | Color |
|---|---|
| Primary text and indicators | #713D56 |
| Financial loss charts | #C77D9E |
| Page background | #FAF0F5 |
| Card background | #FFFFFF |
| Completed actions | #27966C |
| In-progress actions | #E5B340 |
| Overdue actions | #C84C4C |

Corrective action colors communicate remediation status rather than incident severity.

### Acceptance Criteria and Validation

- [x] Successfully import the three synthetic datasets.
- [x] Configure one-to-many relationships.
- [x] Implement DAX measures.
- [x] Display all five primary indicators.
- [x] Display all four analytical charts.
- [x] Display months in English and chronological order.
- [x] Validate department filtering across all visuals using Compliance.
- [x] Save the Power BI report in the project dashboard directory.

#### Validation Results

| Indicator | Overall | Compliance |
|---|---:|---:|
| Total Incidents | 1,000 | 173 |
| Total Financial Loss | €5.46M | €1.06M |
| High Risk Rate | 19.60% | 17.92% |
| Overdue Action Rate | 25.40% | 32.14% |
| Action Completion Rate | 63.00% | 57.14% |

The observed dashboard results matched the expected values for the tested scenarios.

### Deliverables

- `dashboard/operational_risk_monitoring.pbix`
- `dashboard/dashboard_preview.png`
- `notebooks/risk_analysis.ipynb`
- `src/generate_data.py`
- `src/validate_data.py`
- Validated synthetic datasets in `data/processed/`.
- Project documentation in `README.md`.

### Limitations

- All data is synthetic and generated for educational purposes.
- The dataset does not represent any real financial institution.
- The analysis covers January to December 2025.
- Corrective action status is evaluated against the reference date of December 31, 2025.
- The dashboard is a proof of concept, not a production risk monitoring system.
- The report uses imported data rather than a live operational data source.

## Corrective Action Monitoring — Dashboard Extension

### Functional Requirements

- Display total, completed and overdue corrective actions.
- Display the overdue action rate.
- Provide an action-level monitoring table.
- Calculate overdue duration for individual corrective actions.
- Highlight overdue duration through conditional formatting.
- Display corrective actions by department and status.
- Provide independent department, severity and status filters.

### DAX Calculated Column

```dax
Days Overdue =
IF(
    corrective_actions[action_status] = "Overdue",
    DATEDIFF(
        corrective_actions[due_date],
        DATE(2025, 12, 31),
        DAY
    ),
    BLANK()
)
```

### Conditional Formatting

| Days Overdue | Color |
|---|---|
| 1–30 | Yellow |
| 31–90 | Orange |
| Above 90 | Red |

These thresholds are illustrative monitoring criteria.

### Functional Validation

- [x] Display 500 total corrective actions.
- [x] Display 315 completed actions.
- [x] Display 127 overdue actions.
- [x] Display an overall overdue action rate of 25.40%.
- [x] Sort corrective actions by overdue duration.
- [x] Verify conditional formatting for actions overdue by more than 90 days.
- [x] Verify combined department, severity and status filtering.

The combined selection of Compliance, Critical and Overdue returned two corrective actions:

| Action ID | Days Overdue |
|---|---:|
| ACT0019 | 323 |
| ACT0392 | 147 |

### Additional Limitations

- Completed actions are not differentiated by deadline compliance.
- Overdue duration is calculated against a fixed reporting reference date.
- Status filters affect the population used to calculate dashboard indicators.

### Additional Deliverable

- `dashboard/corrective_action_monitoring_preview.png`
