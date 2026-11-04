from pathlib import Path
import json

PROJECT_ROOT = Path(__file__).resolve().parents[2]

REQUIRED_FILES = [
    "app.py",
    "requirements.txt",
    "config/nexus_config.json",
    "config/scenario_config.json",
    "config/dataset_schema.json",
    "framework/master_parameter_framework.json",
    "src/scenario_engine.py",
    "src/nexus_engine.py",
    "src/ai/gemini_client.py",
    "tests/test_nexus_all.py"
]


def check_project_health():
    results = []

    for relative_path in REQUIRED_FILES:
        path = PROJECT_ROOT / relative_path

        results.append({
            "file": relative_path,
            "exists": path.exists(),
            "status": "Available" if path.exists() else "Missing"
        })

    return {
        "total_files_checked": len(results),
        "available": sum(item["exists"] for item in results),
        "missing": sum(not item["exists"] for item in results),
        "file_checks": results
    }


def validate_json_configurations():
    config_files = [
        "config/nexus_config.json",
        "config/scenario_config.json",
        "config/dataset_schema.json",
        "config/sales_rule_config.json",
        "config/churn_rule_config.json",
        "config/complaint_rule_config.json",
        "config/marketing_rule_config.json",
        "framework/master_parameter_framework.json"
    ]

    results = []

    for relative_path in config_files:
        path = PROJECT_ROOT / relative_path

        if not path.exists():
            results.append({
                "file": relative_path,
                "status": "Missing"
            })
            continue

        try:
            with open(path, "r", encoding="utf-8-sig") as file:
                json.load(file)

            status = "Valid JSON"
        except Exception as error:
            status = f"Invalid: {error}"

        results.append({
            "file": relative_path,
            "status": status
        })

    return results
