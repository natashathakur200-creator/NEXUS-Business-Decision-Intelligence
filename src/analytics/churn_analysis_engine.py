import pandas as pd


def analyze_churn_overview(df):
    required = ["customerID", "Churn"]
    missing = [c for c in required if c not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    data = df.copy()
    data["Churn"] = data["Churn"].astype(str).str.strip().str.lower()
    data = data[data["Churn"].isin(["yes", "no"])]

    total = len(data)
    churned = int((data["Churn"] == "yes").sum())
    retained = int((data["Churn"] == "no").sum())

    return {
        "total_customers": total,
        "churned_customers": churned,
        "retained_customers": retained,
        "churn_rate_pct": round(churned / total * 100, 2) if total else None
    }


def analyze_churn_by_dimension(df, dimension):
    if dimension not in df.columns or "Churn" not in df.columns:
        return pd.DataFrame()

    data = df[[dimension, "Churn"]].copy()
    data["Churn"] = data["Churn"].astype(str).str.strip().str.lower()
    data = data[data["Churn"].isin(["yes", "no"])]

    result = data.groupby(dimension, dropna=False).agg(
        Total_Customers=("Churn", "count"),
        Churned_Customers=("Churn", lambda x: (x == "yes").sum())
    ).reset_index()

    result["Churn_Rate_Pct"] = (
        result["Churned_Customers"] / result["Total_Customers"] * 100
    ).round(2)

    return result.sort_values("Churn_Rate_Pct", ascending=False)


def analyze_churn_by_tenure(df):
    if not {"tenure", "Churn"}.issubset(df.columns):
        return pd.DataFrame()

    data = df[["tenure", "Churn"]].copy()
    data["tenure"] = pd.to_numeric(data["tenure"], errors="coerce")
    data = data.dropna(subset=["tenure"])
    data["Tenure_Group"] = pd.cut(
        data["tenure"],
        bins=[-1, 12, 24, 48, 72, float("inf")],
        labels=["0-12 months", "13-24 months", "25-48 months",
                "49-72 months", "Over 72 months"]
    )
    return analyze_churn_by_dimension(data, "Tenure_Group")


def analyze_churn_by_monthly_charges(df):
    if not {"MonthlyCharges", "Churn"}.issubset(df.columns):
        return pd.DataFrame()

    data = df[["MonthlyCharges", "Churn"]].copy()
    data["MonthlyCharges"] = pd.to_numeric(
        data["MonthlyCharges"], errors="coerce"
    )
    data = data.dropna(subset=["MonthlyCharges"])
    data["Charge_Group"] = pd.cut(
        data["MonthlyCharges"], bins=5, duplicates="drop"
    )
    return analyze_churn_by_dimension(data, "Charge_Group")


def run_churn_analysis(df):
    return {
        "scenario": "Customer Churn",
        "overview": analyze_churn_overview(df),
        "contract_analysis": analyze_churn_by_dimension(df, "Contract"),
        "payment_analysis": analyze_churn_by_dimension(df, "PaymentMethod"),
        "internet_analysis": analyze_churn_by_dimension(df, "InternetService"),
        "tenure_analysis": analyze_churn_by_tenure(df),
        "monthly_charges_analysis": analyze_churn_by_monthly_charges(df)
    }
