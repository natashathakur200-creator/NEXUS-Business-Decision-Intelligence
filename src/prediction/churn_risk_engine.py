import pandas as pd


def calculate_churn_risk(df):
    required = ["customerID", "tenure", "MonthlyCharges", "Contract"]

    missing = [column for column in required if column not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    data = df.copy()

    data["tenure"] = pd.to_numeric(data["tenure"], errors="coerce")
    data["MonthlyCharges"] = pd.to_numeric(
        data["MonthlyCharges"], errors="coerce"
    )

    data["Risk_Score"] = 0

    # Shorter tenure is treated as a risk indicator.
    data.loc[data["tenure"] <= 12, "Risk_Score"] += 2
    data.loc[
        (data["tenure"] > 12) & (data["tenure"] <= 24),
        "Risk_Score"
    ] += 1

    # Month-to-month contracts receive an additional risk indicator.
    data.loc[
        data["Contract"].astype(str).str.strip().str.lower()
        == "month-to-month",
        "Risk_Score"
    ] += 2

    # Higher charges are a review signal, not proof of churn.
    charge_median = data["MonthlyCharges"].median()
    data.loc[
        data["MonthlyCharges"] > charge_median,
        "Risk_Score"
    ] += 1

    data["Risk_Level"] = pd.cut(
        data["Risk_Score"],
        bins=[-1, 1, 3, float("inf")],
        labels=["Low", "Medium", "High"]
    )

    data["Risk_Method"] = "Provisional rule-based indicator"

    return data[
        [
            "customerID",
            "tenure",
            "MonthlyCharges",
            "Contract",
            "Risk_Score",
            "Risk_Level",
            "Risk_Method"
        ]
    ].sort_values("Risk_Score", ascending=False)
