import json
from datetime import datetime
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
HISTORY_FILE = PROJECT_ROOT / "logs" / "analysis_history.json"


def save_analysis_history(scenario_id, dataset_name, row_count, status):
    HISTORY_FILE.parent.mkdir(parents=True, exist_ok=True)

    record = {
        "scenario_id": scenario_id,
        "dataset_name": dataset_name,
        "row_count": int(row_count),
        "status": status,
        "timestamp": datetime.now().isoformat(timespec="seconds")
    }

    history = []

    if HISTORY_FILE.exists():
        try:
            with open(HISTORY_FILE, "r", encoding="utf-8") as file:
                history = json.load(file)
        except (json.JSONDecodeError, OSError):
            history = []

    history.append(record)

    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4)

    return record


def get_analysis_history():
    if not HISTORY_FILE.exists():
        return []

    with open(HISTORY_FILE, "r", encoding="utf-8") as file:
        return json.load(file)
