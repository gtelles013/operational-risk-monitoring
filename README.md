
# Operational Risk Monitoring Dashboard

An end-to-end data analytics project designed to simulate operational risk monitoring and corrective action tracking within a fictional banking environment.

## Project Overview

This project demonstrates how data analytics and business intelligence can support operational risk management, permanent control, and management reporting.

The solution combines Python, exploratory data analysis, data validation, relational data modeling, and Power BI to transform synthetic operational risk data into actionable insights.

## Dashboard Preview

### Page 1 — Operational Risk Overview

![Operational Risk Overview](dashboard/dashboard_preview.png)

### Page 2 — Corrective Action Monitoring

![Corrective Action Monitoring](dashboard/corrective_action_monitoring_preview.png)

## Business Objectives

- Monitor operational risk incidents.
- Identify departments and risk categories with the highest financial losses.
- Track monthly incident trends.
- Monitor high-risk incidents through Key Risk Indicators (KRIs).
- Track corrective action completion and overdue remediation activities.
- Identify and prioritize overdue actions based on incident severity and days overdue.
- Support management reporting and risk-based decision-making.

## Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Jupyter Notebook
- Power BI Desktop
- Power Query
- DAX
- Git and GitHub

## Dataset

The project uses reproducible synthetic data representing a fictional banking environment throughout 2025.

| Dataset | Records |
|---|---:|
| Departments | 6 |
| Operational risk incidents | 1,000 |
| Corrective actions | 500 |

All data was generated for educational purposes using a fixed random seed of 42.

The reporting reference date is December 31, 2025.

## Data Quality

The Python validation pipeline implements 17 automated data quality checks, including:

- Unique identifiers.
- Referential integrity.
- Missing mandatory values.
- Non-negative financial losses.
- Date consistency.
- Corrective action status consistency.

Validated datasets are exported only when all checks pass.

## Key Findings

- Total financial losses reached approximately €5.46 million.
- High and critical incidents represented 19.60% of all incidents.
- Critical incidents represented only 5% of incidents but accounted for approximately 58.22% of total financial losses.
- Process Failure was the risk category with the highest financial impact.
- Compliance recorded the highest total financial loss and overdue corrective action rate.
- 315 corrective actions were completed.
- 127 corrective actions were overdue.
- 58 corrective actions remained in progress.
- The overall completion rate was 63%, while the overdue action rate was 25.40%.

These findings reflect the synthetic dataset and should not be interpreted as real banking industry statistics.

## Dashboard Features

### Operational Risk Overview

- Five dynamic KPI and KRI indicators.
- Interactive department filtering.
- Financial loss analysis by department and risk category.
- Monthly incident trend visualization.
- Corrective action status monitoring.

### Corrective Action Monitoring

- Total, completed, and overdue action indicators.
- Dynamic overdue action rate.
- Corrective action tracking by department and status.
- Detailed action-level monitoring table.
- Days overdue calculation using DAX.
- Conditional formatting based on overdue duration.
- Independent department, severity, and action status filters.

## Days Overdue Calculation

A calculated DAX column determines how many days each outstanding overdue action has exceeded its deadline.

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

Conditional formatting highlights overdue actions using illustrative monitoring thresholds:

| Days Overdue | Color |
|---|---|
| 1–30 | Yellow |
| 31–90 | Orange |
| Above 90 | Red |

These thresholds are illustrative and do not represent official banking risk policies.

## Data Model

The relational data model uses one-to-many relationships:

- Departments → Incidents
- Incidents → Corrective Actions

This structure reduces data redundancy and supports dynamic filtering across dashboard visuals.

## Development Approach

The project follows a specification-driven development approach:

1. Requirements definition and specification.
2. Synthetic data generation.
3. Data quality validation.
4. Exploratory data analysis.
5. Power BI implementation.
6. Functional validation.
7. Documentation.

Technical requirements and implementation details are documented in [specs/specification.md](specs/specification.md).

## Project Structure

```text
operational-risk-monitoring/
├── dashboard/
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
├── specs/
├── src/
├── .gitignore
├── README.md
└── requirements.txt
```

## Getting Started

### Prerequisites

- Python 3.11.9
- Git
- Power BI Desktop (Windows)

### Environment Setup

Create a virtual environment:

```bash
python -m venv .venv
```

Activate on Windows (PowerShell):

```powershell
.\.venv\Scripts\Activate.ps1
```

On Linux or macOS:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### Data Generation and Validation

```bash
python src/generate_data.py
python src/validate_data.py
```

### Exploratory Data Analysis

```bash
jupyter notebook
```

Open `notebooks/risk_analysis.ipynb`.

### Power BI Dashboard

Open `dashboard/operational_risk_monitoring.pbix` using Power BI Desktop.

If the project is cloned to another computer, update the CSV source paths in Power Query to point to the local `data/processed/` directory before refreshing the datasets.

## Limitations

- This project is an educational proof of concept.
- All data is synthetic and based on predefined assumptions.
- The project is not affiliated with any financial institution.
- The dashboard uses static imported datasets rather than live operational data sources.
- Financial loss distributions are influenced by predefined severity-based assumptions.
- Completed actions are not currently differentiated by whether they were completed before or after their deadlines.

## Future Improvements

- Automated data refresh.
- Corrective action deadline compliance indicators.
- Action ownership and accountability tracking.
- Integration with authorized operational data sources.

## Skills Demonstrated

Operational Risk Monitoring · Permanent Control · Data Analytics · Business Intelligence · Data Quality · KPI/KRI Reporting · Python · Power BI · DAX · Technical Documentation
