
import pandas as pd
from pathlib import Path

# Define data directories
BASE_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

REFERENCE_DATE = pd.Timestamp("2025-12-31")

# Load datasets
departments = pd.read_csv(
    RAW_DIR / "departments.csv"
)

incidents = pd.read_csv(
    RAW_DIR / "incidents.csv",
    parse_dates=["incident_date"]
)

actions = pd.read_csv(
    RAW_DIR / "corrective_actions.csv",
    parse_dates=[
        "created_date",
        "due_date",
        "completion_date"
    ]
)

# Merge incident dates for validation
action_validation = actions.merge(
    incidents[["incident_id", "incident_date"]],
    on="incident_id",
    how="left"
)

# Calculate expected action status
expected_status = pd.Series(
    "In Progress", index=actions.index
)

expected_status.loc[
    actions["due_date"] < REFERENCE_DATE
] = "Overdue"

expected_status.loc[
    actions["completion_date"].notna()
] = "Completed"

# Data quality checks
checks = {
    "Department count":
        len(departments) == 6,

    "Incident count":
        len(incidents) == 1000,

    "Action count":
        len(actions) == 500,

    "Unique department IDs":
        departments["department_id"].is_unique,

    "Unique incident IDs":
        incidents["incident_id"].is_unique,

    "Unique action IDs":
        actions["action_id"].is_unique,

    "Valid department references":
        incidents["department_id"].isin(
            departments["department_id"]
        ).all(),

    "Valid incident references":
        actions["incident_id"].isin(
            incidents["incident_id"]
        ).all(),

    "No negative financial losses":
        (incidents["financial_loss"] >= 0).all(),

    "No missing department values":
        not departments.isna().any().any(),

    "No missing incident values":
        not incidents.isna().any().any(),

    "No missing mandatory action values":
        not actions.drop(
            columns=["completion_date"]
        ).isna().any().any(),

    "Valid incident dates":
        incidents["incident_date"].between(
            "2025-01-01", REFERENCE_DATE
        ).all(),

    "Actions created after or on incident date":
        (
            action_validation["created_date"]
            >= action_validation["incident_date"]
        ).all(),

    "Valid action deadlines":
        (
            actions["due_date"]
            >= actions["created_date"]
        ).all(),

    "Valid completion dates":
        (
            actions["completion_date"].isna()
            | actions["completion_date"].between(
                actions["created_date"],
                REFERENCE_DATE
            )
        ).all(),

    "Correct action status":
        actions["action_status"].eq(
            expected_status
        ).all()
}

# Display validation results
print("\nDATA QUALITY REPORT")
print("-" * 50)

for check, passed in checks.items():
    result = "PASS" if passed else "FAIL"
    print(f"{result}: {check}")

passed_checks = sum(checks.values())

print("-" * 50)
print(f"Checks passed: {passed_checks}/{len(checks)}")

# Export only if all checks pass
if all(checks.values()):

    departments.to_csv(
        PROCESSED_DIR / "departments.csv",
        index=False
    )

    incidents.to_csv(
        PROCESSED_DIR / "incidents.csv",
        index=False
    )

    actions.to_csv(
        PROCESSED_DIR / "corrective_actions.csv",
        index=False
    )

    print("\nAll validation checks passed!")
    print("Validated datasets exported successfully.")

else:
    raise ValueError("Data quality validation failed.")
