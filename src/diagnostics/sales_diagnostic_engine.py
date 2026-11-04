
import json
from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[2]
CONFIG_PATH = PROJECT_ROOT / "config" / "sales_rule_config.json"


def load_rule_config():
    """Load configurable diagnostic thresholds."""

    with open(CONFIG_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


def run_sales_diagnostics(df):
    """Identify observable sales and profitability patterns."""

    config = load_rule_config()
    thresholds = config["thresholds"]

    required = ["Sales", "Order Date"]
    missing = [c for c in required if c not in df.columns]

    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    data = df.copy()
    data["Order Date"] = pd.to_datetime(
        data["Order Date"], errors="coerce"
    )
    data["Sales"] = pd.to_numeric(
        data["Sales"], errors="coerce"
    )
    data = data.dropna(subset=["Order Date", "Sales"])

    findings = []

    if data.empty:
        return findings

    # R01: Revenue decline
    monthly = (
        data.groupby(data["Order Date"].dt.to_period("M"))["Sales"]
        .sum()
        .sort_index()
    )

    if len(monthly) >= 2:
        latest = monthly.index[-1]
        previous = latest - 1

        if previous in monthly.index:
            current_sales = float(monthly.loc[latest])
            previous_sales = float(monthly.loc[previous])

            if previous_sales != 0:
                change = (
                    (current_sales - previous_sales)
                    / abs(previous_sales)
                ) * 100

                if change <= -thresholds["revenue_decline"]["medium"]:
                    severity = (
                        "High"
                        if change <= -thresholds["revenue_decline"]["high"]
                        else "Medium"
                    )

                    findings.append({
                        "rule_id": "R01",
                        "rule_name": "Revenue decline",
                        "severity": severity,
                        "observed_value": current_sales,
                        "comparison_value": previous_sales,
                        "percentage_change": round(change, 2),
                        "evidence": (
                            f"Sales changed from {previous} to {latest}."
                        ),
                        "interpretation": (
                            "Revenue declined compared with the "
                            "immediately preceding calendar month."
                        )
                    })

    if "Profit" not in data.columns:
        return findings

    data["Profit"] = pd.to_numeric(
        data["Profit"], errors="coerce"
    )
    financial = data.dropna(subset=["Profit"])

    if financial.empty:
        return findings

    # R02: Sales increase but profit decreases
    if len(monthly) >= 2:
        latest = monthly.index[-1]
        previous = latest - 1

        if previous in monthly.index:
            current = financial[
                financial["Order Date"].dt.to_period("M") == latest
            ]
            prior = financial[
                financial["Order Date"].dt.to_period("M") == previous
            ]

            if not current.empty and not prior.empty:
                if (
                    current["Sales"].sum() > prior["Sales"].sum()
                    and current["Profit"].sum() < prior["Profit"].sum()
                ):
                    findings.append({
                        "rule_id": "R02",
                        "rule_name": "Sales up, profit down",
                        "severity": "High",
                        "observed_value": float(current["Profit"].sum()),
                        "comparison_value": float(prior["Profit"].sum()),
                        "percentage_change": None,
                        "evidence": (
                            "Sales increased while total profit decreased."
                        ),
                        "interpretation": (
                            "Higher sales did not translate into "
                            "higher total profit."
                        )
                    })

    # R03: Overall negative profit
    total_profit = float(financial["Profit"].sum())

    if total_profit < 0:
        findings.append({
            "rule_id": "R03",
            "rule_name": "Overall negative profit",
            "severity": "High",
            "observed_value": total_profit,
            "comparison_value": 0,
            "percentage_change": None,
            "evidence": "Total recorded profit is negative.",
            "interpretation": (
                "The analysed records show an overall loss."
            )
        })

    # R04: Profit margin below configured threshold
    total_sales = float(financial["Sales"].sum())

    if total_sales != 0:
        margin = (total_profit / total_sales) * 100
        margin_config = thresholds["profit_margin"]

        if margin < margin_config["review_threshold"]:
            severity = (
                "High"
                if margin < margin_config["high_risk_threshold"]
                else "Medium"
            )

            findings.append({
                "rule_id": "R04",
                "rule_name": "Low profit margin",
                "severity": severity,
                "observed_value": round(margin, 2),
                "comparison_value": margin_config["review_threshold"],
                "percentage_change": None,
                "evidence": (
                    f"Overall profit margin is {margin:.2f}%."
                ),
                "interpretation": (
                    "Profit margin is below the configured review threshold."
                )
            })

    # R05: Regional sales concentration
    if "Region" in financial.columns and total_sales > 0:
        regional = financial.groupby("Region")["Sales"].sum()

        largest_region = regional.idxmax()
        share = float(regional.max()) / total_sales * 100

        concentration_threshold = thresholds[
            "regional_sales_concentration"
        ]["review_threshold"]

        if share >= concentration_threshold:
            findings.append({
                "rule_id": "R05",
                "rule_name": "Regional sales concentration",
                "severity": "Medium",
                "observed_value": round(share, 2),
                "comparison_value": concentration_threshold,
                "percentage_change": None,
                "evidence": (
                    f"{largest_region} contributes {share:.2f}% "
                    "of recorded sales."
                ),
                "interpretation": (
                    "Sales are concentrated in one region. "
                    "This warrants review, not an assumption of risk."
                )
            })

    return findings
