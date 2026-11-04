
import pandas as pd


def _aggregate_by_dimension(df, dimension):
    """Calculate sales and profit by a selected dimension."""

    if dimension not in df.columns:
        return pd.DataFrame()

    if "Sales" not in df.columns:
        return pd.DataFrame()

    data = df.copy()

    data["Sales"] = pd.to_numeric(data["Sales"], errors="coerce")

    aggregations = {
        "Sales": ("Sales", "sum")
    }

    if "Profit" in data.columns:
        data["Profit"] = pd.to_numeric(
            data["Profit"], errors="coerce"
        )
        aggregations["Profit"] = ("Profit", "sum")

    result = (
        data.groupby(dimension, dropna=False)
        .agg(**aggregations)
        .reset_index()
        .sort_values("Sales", ascending=False)
    )

    return result


def analyze_sales_by_region(df):
    return _aggregate_by_dimension(df, "Region")


def analyze_sales_by_category(df):
    return _aggregate_by_dimension(df, "Category")


def analyze_sales_by_product(df):
    return _aggregate_by_dimension(df, "Product Name")


def analyze_sales_by_segment(df):
    return _aggregate_by_dimension(df, "Segment")


def analyze_discount_performance(df):
    """Analyse sales and profitability across discount levels."""

    required = ["Discount", "Sales"]

    if not all(column in df.columns for column in required):
        return pd.DataFrame()

    data = df.copy()

    data["Sales"] = pd.to_numeric(data["Sales"], errors="coerce")
    data["Discount"] = pd.to_numeric(
        data["Discount"], errors="coerce"
    )

    aggregations = {
        "Sales": ("Sales", "sum"),
        "Records": ("Sales", "count")
    }

    if "Profit" in data.columns:
        data["Profit"] = pd.to_numeric(
            data["Profit"], errors="coerce"
        )
        aggregations["Profit"] = ("Profit", "sum")

    result = (
        data.groupby("Discount", dropna=False)
        .agg(**aggregations)
        .reset_index()
        .sort_values("Discount")
    )

    return result
