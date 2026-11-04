import json
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]
CONFIG_PATH = PROJECT_ROOT / "config" / "marketing_rule_config.json"


def load_marketing_rules():
    with open(CONFIG_PATH, "r", encoding="utf-8-sig") as file:
        return json.load(file)


def diagnose_marketing_performance(df):
    required = ["AdSpend", "Conversion"]
    missing = [c for c in required if c not in df.columns]
    if missing:
        raise ValueError(f"Missing columns: {missing}")

    rules = load_marketing_rules()
    data = df.copy()

    data["AdSpend"] = pd.to_numeric(data["AdSpend"], errors="coerce")
    data["Conversion"] = pd.to_numeric(
        data["Conversion"], errors="coerce"
    )
    data = data.dropna(subset=required)

    findings = []

    if len(data) == 0:
        return findings

    overall_rate = data["Conversion"].mean() * 100
    spend_median = data["AdSpend"].median()

    for dimension in ["CampaignChannel", "CampaignType", "AdvertisingPlatform"]:
        if dimension not in data.columns:
            continue

        grouped = data.groupby(dimension, dropna=False).agg(
            Records=("Conversion", "count"),
            Spend=("AdSpend", "sum"),
            Conversions=("Conversion", "sum"),
            Conversion_Rate=("Conversion", "mean")
        ).reset_index()

        grouped["Conversion_Rate"] *= 100

        for _, row in grouped.iterrows():
            if (
                row["Spend"] >= spend_median
                and row["Conversion_Rate"]
                < overall_rate - rules["low_conversion_gap_pct"]
            ):
                findings.append({
                    "rule": "High spend with below-average conversion",
                    "dimension": dimension,
                    "group": str(row[dimension]),
                    "severity": "Medium",
                    "evidence": (
                        f"{dimension} group {row[dimension]} has "
                        f"conversion of {row['Conversion_Rate']:.2f}%, "
                        f"below overall {overall_rate:.2f}%."
                    )
                })

    return findings

