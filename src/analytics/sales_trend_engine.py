
import pandas as pd


def analyze_sales_trends(df):
    """
    Analyse monthly sales and profit trends.

    Uses Order Date and Sales.
    Compares each month with the previous available month.
    """

    required = ["Order Date", "Sales"]

    missing = [col for col in required if col not in df.columns]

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

    if data.empty:
        raise ValueError("No valid dates and sales values available.")

    aggregations = {"Sales": ("Sales", "sum")}

    if "Profit" in data.columns:
        data["Profit"] = pd.to_numeric(
            data["Profit"], errors="coerce"
        )
        aggregations["Profit"] = ("Profit", "sum")

    monthly = (
        data.groupby(data["Order Date"].dt.to_period("M"))
        .agg(**aggregations)
        .reset_index()
        .rename(columns={"Order Date": "Month"})
    )

    monthly["Month"] = monthly["Month"].astype(str)

    monthly["MoM Growth (%)"] = (
        monthly["Sales"].pct_change() * 100
    )

    # Year-over-year comparison for the same calendar month
    monthly["Year"] = pd.to_datetime(
        monthly["Month"]
    ).dt.year

    monthly["Month Number"] = pd.to_datetime(
        monthly["Month"]
    ).dt.month

    monthly["YoY Growth (%)"] = None

    for index, row in monthly.iterrows():
        previous = monthly[
            (monthly["Year"] == row["Year"] - 1)
            & (monthly["Month Number"] == row["Month Number"])
        ]

        if not previous.empty:
            previous_sales = previous.iloc[0]["Sales"]

            if previous_sales != 0:
                monthly.loc[index, "YoY Growth (%)"] = (
                    (row["Sales"] - previous_sales)
                    / abs(previous_sales)
                ) * 100

    return monthly
