
import pandas as pd
import numpy as np
from pathlib import Path

# Reproducibility
rng = np.random.default_rng(42)

# Project configuration
N_INCIDENTS = 1000
N_ACTIONS = 500

START_DATE = "2025-01-01"
END_DATE = "2025-12-31"
REFERENCE_DATE = pd.Timestamp(END_DATE)

# Output directory
OUTPUT_DIR = Path(__file__).resolve().parents[1] / "data" / "raw"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Create departments dataset
departments = pd.DataFrame({
    "department_id": [
        "D001", "D002", "D003",
        "D004", "D005", "D006"
    ],
    "department_name": [
        "Payment Operations",
        "IT & Infrastructure",
        "Customer Service",
        "Compliance",
        "Credit Operations",
        "Cybersecurity"
    ]
})

# Export dataset
departments.to_csv(
    OUTPUT_DIR / "departments.csv",
    index=False
)

print(departments)
print("\nDepartments dataset created successfully!")

# Generate operational risk incidents

risk_categories = [
    "Process Failure",
    "Human Error",
    "System Failure",
    "Cybersecurity Incident",
    "Fraud",
    "External Event"
]

risk_probabilities = [
    0.30, 0.25, 0.20,
    0.10, 0.10, 0.05
]

severity_levels = [
    "Low", "Medium", "High", "Critical"
]

severity_probabilities = [
    0.45, 0.35, 0.15, 0.05
]

# Generate random incident dates
date_range = pd.date_range(
    START_DATE,
    END_DATE,
    freq="D"
)

# Create incidents dataset
incidents = pd.DataFrame({
    "incident_id": [
        f"INC{i:04d}"
        for i in range(1, N_INCIDENTS + 1)
    ],
    "department_id": rng.choice(
        departments["department_id"],
        size=N_INCIDENTS
    ),
    "incident_date": rng.choice(
        date_range,
        size=N_INCIDENTS
    ),
    "risk_category": rng.choice(
        risk_categories,
        size=N_INCIDENTS,
        p=risk_probabilities
    ),
    "severity": rng.choice(
        severity_levels,
        size=N_INCIDENTS,
        p=severity_probabilities
    ),
    "status": rng.choice(
        ["Open", "Under Investigation", "Closed"],
        size=N_INCIDENTS,
        p=[0.15, 0.20, 0.65]
    )
})

# Financial loss ranges by severity
loss_ranges = {
    "Low": (0, 500),
    "Medium": (500, 5000),
    "High": (5000, 25000),
    "Critical": (25000, 100000)
}

# Probability of financial loss
loss_probabilities = {
    "Low": 0.30,
    "Medium": 0.50,
    "High": 0.80,
    "Critical": 0.95
}

def generate_financial_loss(severity):
    if rng.random() > loss_probabilities[severity]:
        return 0.0

    minimum, maximum = loss_ranges[severity]

    return round(
        rng.uniform(minimum, maximum), 2
    )

incidents["financial_loss"] = (
    incidents["severity"].apply(
        generate_financial_loss
    )
)

# Sort incidents by date
incidents = incidents.sort_values(
    "incident_date"
).reset_index(drop=True)

# Export dataset
incidents.to_csv(
    OUTPUT_DIR / "incidents.csv",
    index=False
)

print("\nIncidents dataset created successfully!")
print(incidents.head())
print(f"\nTotal incidents: {len(incidents)}")
print("\nSeverity distribution:")
print(incidents["severity"].value_counts())

# Generate corrective actions

action_types = {
    "Process Failure": "Review internal procedures",
    "Human Error": "Provide staff training",
    "System Failure": "Improve system monitoring",
    "Cybersecurity Incident": "Review security controls",
    "Fraud": "Strengthen fraud detection",
    "External Event": "Review contingency plan"
}

# Select incidents requiring corrective actions
selected_incidents = incidents.iloc[
    rng.choice(
        len(incidents),
        size=N_ACTIONS,
        replace=True
    )
].reset_index(drop=True)

actions = pd.DataFrame({
    "action_id": [
        f"ACT{i:04d}"
        for i in range(1, N_ACTIONS + 1)
    ],
    "incident_id": selected_incidents["incident_id"],
    "action_description": selected_incidents[
        "risk_category"
    ].map(action_types),
    "created_date": selected_incidents["incident_date"]
})

# Define deadlines between 15 and 90 days
actions["due_date"] = (
    actions["created_date"]
    + pd.to_timedelta(
        rng.integers(15, 91, size=N_ACTIONS),
        unit="D"
    )
)

# Simulate potential completion dates
completion_dates = (
    actions["created_date"]
    + pd.to_timedelta(
        rng.integers(5, 121, size=N_ACTIONS),
        unit="D"
    )
)

# Simulate completed actions
completed_mask = (
    (rng.random(N_ACTIONS) < 0.75)
    & (completion_dates <= REFERENCE_DATE)
)

actions["completion_date"] = (
    completion_dates.where(completed_mask)
)

# Determine action status
actions["action_status"] = np.select(
    [
        actions["completion_date"].notna(),
        actions["due_date"] < REFERENCE_DATE
    ],
    [
        "Completed",
        "Overdue"
    ],
    default="In Progress"
)

# Export dataset
actions.to_csv(
    OUTPUT_DIR / "corrective_actions.csv",
    index=False
)

print("\nCorrective actions created successfully!")
print(f"Total actions: {len(actions)}")
print(actions["action_status"].value_counts())
