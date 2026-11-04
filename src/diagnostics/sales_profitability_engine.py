
import pandas as pd


def analyze_product_profitability(df):
    """Analyse sales and profitability at product level."""

    required = ["Product Name", "Sales", "Profit"]

    missing = [c for c in required if c not in df.columns]

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    data = df.copy()

    data["Sales"] = pd.to_numeric(data["Sales"], errors="coerce")
    data["Profit"] = pd.to_numeric(data["Profit"], errors="coerce")

    result = (
        data.groupby("Product Name", dropna=False)
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Records=("Product Name", "size")
        )
        .reset_index()
    )

    result["Profit Margin (%)"] = (
        result["Profit"] / result["Sales"].replace(0, float("nan"))
    ) * 100

    result["Profitability Status"] = result["Profit"].apply(
        lambda value: (
            "Loss-making" if value < 0
            else "Profitable" if value > 0
            else "Break-even"
        )
    )

    return result.sort_values("Profit")


def analyze_category_profitability(df):
    """Analyse profitability by product category."""

    required = ["Category", "Sales", "Profit"]

    if not all(c in df.columns for c in required):
        return pd.DataFrame()

    data = df.copy()
    data["Sales"] = pd.to_numeric(data["Sales"], errors="coerce")
    data["Profit"] = pd.to_numeric(data["Profit"], errors="coerce")

    result = (
        data.groupby("Category", dropna=False)
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum")
        )
        .reset_index()
    )

    result["Profit Margin (%)"] = (
        result["Profit"] / result["Sales"].replace(0, float("nan"))
    ) * 100

    return result.sort_values("Profit")


def identify_loss_making_products(df):
    """Return products with negative aggregate profit."""

    result = analyze_product_profitability(df)

    return result[result["Profit"] < 0].copy()
