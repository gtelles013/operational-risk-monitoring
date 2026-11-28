# Operational Risk Monitoring Dashboard

An end-to-end data analytics project designed to simulate operational risk monitoring and corrective action tracking within a fictional banking environment.

## Project Overview

This project demonstrates how data analytics and business intelligence can support operational risk management, permanent control, and management reporting.

The solution combines Python, exploratory data analysis, data validation, relational data modeling, and Power BI to transform synthetic operational risk data into actionable insights.

## Dashboard Preview

![Operational Risk Monitoring Dashboard](dashboard/dashboard_preview.png)

## Business Objectives

- Monitor operational risk incidents.
- Identify departments and risk categories with the highest financial losses.
- Track monthly incident trends.
- Monitor high-risk incidents through Key Risk Indicators (KRIs).
- Track corrective action completion and overdue remediation activities.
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

All data was generated for educational purposes using a fixed random seed.

## Key Findings

- Total financial losses reached approximately €5.46 million.
- High and critical incidents represented 19.60% of all incidents.
- Critical incidents represented only 5% of incidents but accounted for approximately 58.22% of total financial losses.
- Process Failure was the risk category with the highest financial impact.
- Compliance recorded the highest total financial loss and overdue corrective action rate.
- The overall corrective action completion rate was 63%, while 25.40% of actions were overdue.

These findings reflect the synthetic dataset and should not be interpreted as real banking industry statistics.

## Dashboard Features

- Five dynamic KPI and KRI indicators.
- Interactive department filtering.
- Financial loss analysis by department and risk category.
- Monthly incident trend visualization.
- Corrective action status monitoring.
- DAX measures and calculated columns.
- Relational data model with one-to-many relationships.

## Development Approach

The project follows a specification-driven development approach:

1. Requirements definition and specification.
2. Synthetic data generation.
3. Data quality validation.
4. Exploratory data analysis.
5. Power BI implementation.
6. Functional validation.
7. Documentation.

Technical requirements, implementation details, and acceptance criteria are documented in [specs/specification.md](specs/specification.md).

## Project Structure

```text
operational-risk-monitoring/
├── dashboard/
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
├── reports/
├── specs/
├── src/
├── .gitignore
├── README.md
└── requirements.txt
```

## Getting Started

Install the required Python dependencies:

```bash
pip install -r requirements.txt
```

Generate and validate the synthetic datasets:

```bash
python src/generate_data.py
python src/validate_data.py
```

Explore the analysis in the Jupyter Notebook and open the `.pbix` file using Power BI Desktop.

## Limitations

This project is an educational proof of concept. It does not use confidential, proprietary, or real banking data and is not affiliated with any financial institution.

The dashboard uses static imported datasets rather than live operational data sources.

## Skills Demonstrated

Operational Risk Monitoring · Data Analytics · Business Intelligence · Data Quality · KPI/KRI Reporting · Python · Power BI · DAX · Technical Documentation