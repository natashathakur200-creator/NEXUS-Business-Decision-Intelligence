import json
import pandas as pd
from pathlib import Path

from src.scenario_engine import run_scenario_analysis
from src.nexus_engine import run_nexus_decision_engine

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"

SCENARIOS = {
    "S01": ("Sample - Superstore.csv", "cp1252"),
    "S02": ("WA_Fn-UseC_-Telco-Customer-Churn.csv", "utf-8"),
    "S04": ("digital_marketing_campaign_dataset.csv", "utf-8")
}


def run_test(scenario_id, filename, encoding):
    print(f"\nTesting {scenario_id}: {filename}")

    df = pd.read_csv(DATA / filename, encoding=encoding)

    results = run_scenario_analysis(df, scenario_id)

    if not results.get("scenario"):
        raise AssertionError("Scenario name is missing.")

    print("PASS: Analysis engine returned results.")

    report = run_nexus_decision_engine(
        df,
        scenario_id,
        use_ai=False
    )

    if not report.get("report"):
        raise AssertionError("Executive report was not generated.")

    print("PASS: NEXUS decision workflow completed.")


def main():
    print("=" * 55)
    print("NEXUS CONSOLIDATED TEST SUITE")
    print("=" * 55)

    passed = 0
    failed = 0

    for scenario_id, (filename, encoding) in SCENARIOS.items():
        try:
            run_test(scenario_id, filename, encoding)
            passed += 1
        except Exception as error:
            failed += 1
            print(f"FAILED: {type(error).__name__}: {error}")

    print("\n" + "=" * 55)
    print(f"PASSED: {passed}")
    print(f"FAILED: {failed}")
    print("=" * 55)

    print(
        "\nComplaint scenario S03 is excluded from this first test "
        "because its 5.45 GB dataset needs a dedicated memory-safe "
        "testing workflow."
    )


if __name__ == "__main__":
    main()
