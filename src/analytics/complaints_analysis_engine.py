import pandas as pd


def load_complaints_data(file_path, chunksize=200000):
    """Load a large complaint CSV in manageable chunks."""
    chunks = []

    for chunk in pd.read_csv(
        file_path,
        chunksize=chunksize,
        low_memory=False
    ):
        chunks.append(chunk)

    if not chunks:
        return pd.DataFrame()

    return pd.concat(chunks, ignore_index=True)


def analyze_complaint_overview(df):
    required = ["Complaint ID", "Product"]
    missing = [c for c in required if c not in df.columns]

    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    return {
        "total_complaints": int(len(df)),
        "unique_complaints": int(df["Complaint ID"].nunique()),
        "products_covered": int(df["Product"].nunique()),
        "missing_product_values": int(df["Product"].isna().sum())
    }


def analyze_complaints_by_dimension(df, dimension):
    if dimension not in df.columns:
        return pd.DataFrame()

    result = (
        df.groupby(dimension, dropna=False)
        .agg(
            Complaint_Count=("Complaint ID", "count")
        )
        .reset_index()
        .sort_values("Complaint_Count", ascending=False)
    )

    result["Complaint_Share_Pct"] = (
        result["Complaint_Count"] / max(len(df), 1) * 100
    ).round(2)

    return result


def analyze_complaints_by_product(df):
    return analyze_complaints_by_dimension(df, "Product")


def analyze_complaints_by_issue(df):
    return analyze_complaints_by_dimension(df, "Issue")


def analyze_complaints_by_company(df):
    return analyze_complaints_by_dimension(df, "Company")


def analyze_complaints_by_state(df):
    return analyze_complaints_by_dimension(df, "State")


def analyze_complaints_by_channel(df):
    return analyze_complaints_by_dimension(df, "Submitted via")


def analyze_complaint_response_timeliness(df):
    if "Timely response?" not in df.columns:
        return pd.DataFrame()

    data = df["Timely response?"].value_counts(dropna=False).reset_index()
    data.columns = ["Response_Status", "Complaint_Count"]

    data["Share_Pct"] = (
        data["Complaint_Count"] / max(len(df), 1) * 100
    ).round(2)

    return data


def analyze_complaint_trends(df):
    if "Date received" not in df.columns:
        return pd.DataFrame()

    data = df[["Date received", "Complaint ID"]].copy()
    data["Date received"] = pd.to_datetime(
        data["Date received"], errors="coerce"
    )
    data = data.dropna(subset=["Date received"])

    data["Month"] = data["Date received"].dt.to_period("M")

    return (
        data.groupby("Month")
        .size()
        .reset_index(name="Complaint_Count")
        .sort_values("Month")
    )


def run_complaints_analysis(df):
    return {
        "scenario": "Increase in Customer Complaints",
        "overview": analyze_complaint_overview(df),
        "product_analysis": analyze_complaints_by_product(df),
        "issue_analysis": analyze_complaints_by_issue(df),
        "company_analysis": analyze_complaints_by_company(df),
        "state_analysis": analyze_complaints_by_state(df),
        "channel_analysis": analyze_complaints_by_channel(df),
        "response_timeliness": analyze_complaint_response_timeliness(df),
        "monthly_trends": analyze_complaint_trends(df)
    }
