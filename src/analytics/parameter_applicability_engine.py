import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
FRAMEWORK_PATH = PROJECT_ROOT / "framework" / "master_parameter_framework.json"


def load_master_framework():
    with open(FRAMEWORK_PATH, "r", encoding="utf-8-sig") as file:
        return json.load(file)


def assess_parameter_applicability(df=None, columns=None):
    framework = load_master_framework()

    if columns is None:
        if df is None:
            raise ValueError("Provide a DataFrame or column names.")
        columns = df.columns

    available_columns = set(columns)

    dimensions = framework.get(
        "analytical_dimensions",
        framework.get("dimensions", [])
    )

    results = []

    for dimension in dimensions:
        required = dimension.get("required_fields", [])
        available = [field for field in required if field in available_columns]
        missing = [field for field in required if field not in available_columns]

        if not required:
            status = "Requires validation"
        elif not missing:
            status = "Applicable"
        elif available:
            status = "Partially applicable"
        else:
            status = "Not applicable"

        results.append({
            "dimension_id": dimension.get("id"),
            "dimension": dimension.get("name"),
            "status": status,
            "available_fields": available,
            "missing_fields": missing
        })

    return results
