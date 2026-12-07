from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATASET_REGISTRY = {
    "S01": {
        "name": "Sample Superstore",
        "scenario": "Sales / Revenue Decline",
        "filename": "Sample - Superstore.csv",
        "encoding": "cp1252"
    },
    "S02": {
        "name": "Telco Customer Churn",
        "scenario": "Customer Churn",
        "filename": "WA_Fn-UseC_-Telco-Customer-Churn.csv",
        "encoding": "utf-8"
    },
    "S03": {
        "name": "CFPB Consumer Complaints",
        "scenario": "Increase in Customer Complaints",
        "filename": "complaints.csv",
        "encoding": "utf-8",
        "large_file": True
    },
    "S04": {
        "name": "Digital Marketing Campaign",
        "scenario": "Marketing Performance Analysis",
        "filename": "digital_marketing_campaign_dataset.csv",
        "encoding": "utf-8"
    }
}


def get_dataset_info(scenario_id):
    if scenario_id not in DATASET_REGISTRY:
        raise ValueError(f"Unknown scenario ID: {scenario_id}")

    info = DATASET_REGISTRY[scenario_id].copy()
    info["path"] = str(PROJECT_ROOT / "data" / info["filename"])
    info["exists"] = Path(info["path"]).exists()

    return info


def get_all_datasets():
    return {
        scenario_id: get_dataset_info(scenario_id)
        for scenario_id in DATASET_REGISTRY
    }
