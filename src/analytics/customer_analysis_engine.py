
import pandas as pd


def analyze_customer_performance(df):
    """Analyse customer-level sales and profitability."""

    required = ["Customer ID", "Sales"]

    missing = [c for c in required if c not in df.columns]

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    data = df.copy()
    data["Sales"] = pd.to_numeric(
        data["Sales"], errors="coerce"
    )

    aggregations = {
        "Sales": ("Sales", "sum"),
        "Order Count": (
            "Order ID", "nunique"
        ) if "Order ID" in data.columns else ("Sales", "count")
    }

    if "Profit" in data.columns:
        data["Profit"] = pd.to_numeric(
            data["Profit"], errors="coerce"
        )
        aggregations["Profit"] = ("Profit", "sum")

    result = (
        data.groupby("Customer ID", dropna=False)
        .agg(**aggregations)
        .reset_index()
    )

    if "Profit" in result.columns:
        result["Profit Margin (%)"] = (
            result["Profit"]
            / result["Sales"].replace(0, float("nan"))
        ) * 100

    result["Customer Type"] = result["Order Count"].apply(
        lambda count: (
            "Repeat Customer" if count > 1
            else "Single-Order Customer"
        )
    )

    return result.sort_values("Sales", ascending=False)


def calculate_customer_metrics(df):
    """Calculate overall customer behaviour metrics."""

    result = analyze_customer_performance(df)

    total_customers = int(result["Customer ID"].nunique())

    repeat_customers = int(
        (result["Order Count"] > 1).sum()
    )

    repeat_rate = (
        repeat_customers / total_customers * 100
        if total_customers else 0
    )

    return {
        "Total Customers": total_customers,
        "Repeat Customers": repeat_customers,
        "Single-Order Customers": total_customers - repeat_customers,
        "Repeat Customer Rate (%)": round(repeat_rate, 2)
    }
