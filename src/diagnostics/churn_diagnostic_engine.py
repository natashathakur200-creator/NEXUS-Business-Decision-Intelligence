import json
from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]
CONFIG_PATH = PROJECT_ROOT / "config" / "churn_rule_config.json"


def load_churn_rules():
    with open(CONFIG_PATH, "r", encoding="utf-8-sig") as file:
        return json.load(file)


def diagnose_churn(df):
    if "Churn" not in df.columns:
        raise ValueError("Churn column is required.")

    rules = load_churn_rules()
    threshold = rules["high_churn_rate_threshold"]
    review_threshold = rules["review_churn_rate_threshold"]

    findings = []

    dimensions = [
        "Contract",
        "PaymentMethod",
        "InternetService"
    ]

    data = df.copy()
    data["Churn"] = data["Churn"].astype(str).str.strip().str.lower()
    data = data[data["Churn"].isin(["yes", "no"])]

    for dimension in dimensions:
        if dimension not in data.columns:
            continue

        grouped = data.groupby(dimension, dropna=False)["Churn"].agg(
            total="count",
            churned=lambda x: (x == "yes").sum()
        ).reset_index()

        grouped["churn_rate"] = (
            grouped["churned"] / grouped["total"] * 100
        )

        for _, row in grouped.iterrows():
            rate = round(float(row["churn_rate"]), 2)

            if rate >= threshold:
                severity = "High"
            elif rate >= review_threshold:
                severity = "Medium"
            else:
                continue

            findings.append({
                "dimension": dimension,
                "group": str(row[dimension]),
                "customers": int(row["total"]),
                "churned_customers": int(row["churned"]),
                "churn_rate_pct": rate,
                "severity": severity,
                "evidence": (
                    f"{row[dimension]} has a churn rate of {rate}% "
                    f"across {int(row['total'])} customers."
                )
            })

    return findings

