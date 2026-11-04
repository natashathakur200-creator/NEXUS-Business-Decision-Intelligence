
import pandas as pd


def analyze_discount_impact(df):
    """Analyse sales and profitability across discount levels."""

    required = ["Discount", "Sales", "Profit"]
    missing = [c for c in required if c not in df.columns]

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    data = df.copy()

    for column in required:
        data[column] = pd.to_numeric(
            data[column], errors="coerce"
        )

    data = data.dropna(subset=required)

    result = (
        data.groupby("Discount", dropna=False)
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Records=("Discount", "size")
        )
        .reset_index()
        .sort_values("Discount")
    )

    result["Profit Margin (%)"] = (
        result["Profit"]
        / result["Sales"].replace(0, float("nan"))
    ) * 100

    result["Profitability Status"] = result["Profit"].apply(
        lambda value: (
            "Loss-making" if value < 0
            else "Profitable" if value > 0
            else "Break-even"
        )
    )

    return result
