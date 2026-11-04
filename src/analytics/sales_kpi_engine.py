
import pandas as pd


def calculate_sales_kpis(df):
    """
    Calculate core business KPIs for the Sales scenario.
    Uses aggregate totals for financial ratios.
    """

    required = ["Sales"]

    missing = [column for column in required if column not in df.columns]

    if missing:
        raise ValueError(
            f"Cannot calculate sales KPIs. Missing columns: {missing}"
        )

    sales = pd.to_numeric(df["Sales"], errors="coerce")
    total_sales = float(sales.sum())

    kpis = {
        "Total Sales": total_sales,
        "Average Sales per Record": (
            float(sales.mean()) if sales.notna().any() else None
        )
    }

    if "Profit" in df.columns:
        profit = pd.to_numeric(df["Profit"], errors="coerce")
        total_profit = float(profit.sum())

        kpis["Total Profit"] = total_profit
        kpis["Profit Margin (%)"] = (
            (total_profit / total_sales) * 100
            if total_sales != 0 else None
        )

    if "Quantity" in df.columns:
        quantity = pd.to_numeric(df["Quantity"], errors="coerce")
        kpis["Total Quantity"] = (
            float(quantity.sum()) if quantity.notna().any() else None
        )

    if "Order ID" in df.columns:
        order_count = int(df["Order ID"].nunique())
        kpis["Distinct Orders"] = order_count
        kpis["Average Order Value"] = (
            total_sales / order_count if order_count > 0 else None
        )

    return kpis
