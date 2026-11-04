import pandas as pd


def compare_complaint_periods(df, dimension):
    required = ["Date received", "Complaint ID", dimension]
    missing = [c for c in required if c not in df.columns]

    if missing:
        return pd.DataFrame()

    data = df[required].copy()
    data["Date received"] = pd.to_datetime(
        data["Date received"], errors="coerce"
    )
    data = data.dropna(subset=["Date received"])

    data["Month"] = data["Date received"].dt.to_period("M")

    monthly = (
        data.groupby(["Month", dimension])["Complaint ID"]
        .count()
        .unstack(fill_value=0)
        .sort_index()
    )

    if len(monthly) < 2:
        return pd.DataFrame()

    latest = monthly.index[-1]
    previous = latest - 1

    if previous not in monthly.index:
        return pd.DataFrame()

    result = pd.DataFrame({
        "Previous_Month_Complaints": monthly.loc[previous],
        "Latest_Month_Complaints": monthly.loc[latest]
    })

    result["Change"] = (
        result["Latest_Month_Complaints"]
        - result["Previous_Month_Complaints"]
    )

    result["Change_Pct"] = (
        result["Change"]
        / result["Previous_Month_Complaints"].replace(0, pd.NA)
        * 100
    ).round(2)

    result["Dimension"] = dimension
    result["Group"] = result.index.astype(str)

    return result.reset_index(drop=True).sort_values(
        "Change", ascending=False
    )


def analyze_complaint_product_contribution(df):
    return compare_complaint_periods(df, "Product")


def analyze_complaint_issue_contribution(df):
    return compare_complaint_periods(df, "Issue")


def analyze_complaint_company_contribution(df):
    return compare_complaint_periods(df, "Company")
