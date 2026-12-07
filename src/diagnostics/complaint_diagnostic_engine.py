import json
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]
CONFIG_PATH = PROJECT_ROOT / "config" / "complaint_rule_config.json"


def load_complaint_rules():
    with open(CONFIG_PATH, "r", encoding="utf-8-sig") as file:
        return json.load(file)


def diagnose_complaint_summary(results):
    """Evaluate aggregated results from the memory-safe complaints engine."""
    rules = load_complaint_rules()
    findings = []

    overview = results.get("overview", {})
    total = overview.get("total_complaints", 0)

    products = results.get("product_analysis", pd.DataFrame())

    if total and not products.empty:
        top_product = products.iloc[0]
        share = float(top_product["Complaint_Count"]) / total * 100

        if share >= rules["product_concentration_threshold_pct"]:
            findings.append({
                "rule": "Product complaint concentration",
                "severity": "Medium",
                "evidence": (
                    f"{top_product['Product']} accounts for "
                    f"{share:.2f}% of all complaints."
                )
            })

    responses = results.get("response_timeliness", pd.DataFrame())

    if not responses.empty:
        valid = responses[
            responses["Response_Status"].astype(str).str.strip().str.lower()
            .isin(["yes", "no"])
        ]

        valid_total = int(valid["Complaint_Count"].sum())
        no_count = int(
            valid.loc[
                valid["Response_Status"].astype(str).str.strip().str.lower()
                == "no",
                "Complaint_Count"
            ].sum()
        )

        if valid_total:
            untimely_rate = no_count / valid_total * 100

            if untimely_rate >= rules["untimely_response_threshold_pct"]:
                findings.append({
                    "rule": "Untimely response rate",
                    "severity": "High",
                    "evidence": (
                        f"{untimely_rate:.2f}% of complaints with a "
                        "Yes/No timeliness value are marked No."
                    )
                })

    monthly = results.get("monthly_trends", pd.DataFrame())

    if not monthly.empty and len(monthly) >= 2:
        monthly = monthly.copy()
        monthly["Month"] = pd.PeriodIndex(monthly["Month"], freq="M")
        monthly = monthly.sort_values("Month")

        latest = monthly.iloc[-1]
        previous_period = latest["Month"] - 1
        previous_rows = monthly[monthly["Month"] == previous_period]

        if not previous_rows.empty:
            old_count = int(previous_rows.iloc[0]["Complaint_Count"])
            new_count = int(latest["Complaint_Count"])

            if old_count > 0:
                change = (new_count - old_count) / old_count * 100

                if change >= rules["monthly_increase_threshold_pct"]:
                    findings.append({
                        "rule": "Monthly complaint increase",
                        "severity": "High",
                        "evidence": (
                            f"Complaint volume increased by {change:.2f}% "
                            f"from {previous_period} to {latest['Month']}. "
                            "The latest month may be incomplete."
                        )
                    })

    return findings


def diagnose_complaints(df):
    required = ["Complaint ID", "Product"]
    missing = [c for c in required if c not in df.columns]

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    rules = load_complaint_rules()
    findings = []
    total = len(df)

    product_counts = df["Product"].value_counts(dropna=True)

    if total and not product_counts.empty:
        product = product_counts.index[0]
        share = product_counts.iloc[0] / total * 100

        if share >= rules["product_concentration_threshold_pct"]:
            findings.append({
                "rule": "Product complaint concentration",
                "severity": "Medium",
                "evidence": (
                    f"{product} accounts for {share:.2f}% "
                    "of all records in the analysed dataset."
                )
            })

    if "Timely response?" in df.columns:
        responses = df["Timely response?"].astype(str).str.strip().str.lower()
        valid = responses[responses.isin(["yes", "no"])]

        if len(valid):
            untimely_rate = (valid == "no").mean() * 100

            if untimely_rate >= rules["untimely_response_threshold_pct"]:
                findings.append({
                    "rule": "Untimely response rate",
                    "severity": "High",
                    "evidence": (
                        f"{untimely_rate:.2f}% of records with a valid "
                        "timeliness value are marked No."
                    )
                })

    if "Date received" in df.columns:
        dates = pd.to_datetime(df["Date received"], errors="coerce")
        monthly = dates.dropna().dt.to_period("M").value_counts().sort_index()

        if len(monthly) >= 2:
            latest = monthly.index[-1]
            previous = latest - 1

            if previous in monthly.index:
                old_count = int(monthly[previous])
                new_count = int(monthly[latest])

                if old_count > 0:
                    change = (new_count - old_count) / old_count * 100

                    if change >= rules["monthly_increase_threshold_pct"]:
                        findings.append({
                            "rule": "Monthly complaint increase",
                            "severity": "High",
                            "evidence": (
                                f"Complaint volume increased by "
                                f"{change:.2f}% from {previous} to {latest}."
                            )
                        })

    return findings
