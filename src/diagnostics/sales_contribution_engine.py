
import pandas as pd


def compare_dimension_periods(
    df,
    dimension,
    date_column="Order Date",
    metric="Sales"
):
    """
    Compare a business dimension across the latest
    two consecutive calendar months.

    Identifies contribution to observed change,
    not proven causation.
    """

    required = [dimension, date_column, metric]
    missing = [c for c in required if c not in df.columns]

    if missing:
        return pd.DataFrame()

    data = df[required].copy()

    data[date_column] = pd.to_datetime(
        data[date_column], errors="coerce"
    )
    data[metric] = pd.to_numeric(
        data[metric], errors="coerce"
    )

    data = data.dropna(subset=[date_column, metric])

    if data.empty:
        return pd.DataFrame()

    data["Period"] = data[date_column].dt.to_period("M")

    monthly = (
        data.groupby(["Period", dimension], dropna=False)[metric]
        .sum()
        .unstack(fill_value=0)
        .sort_index()
    )

    latest_period = monthly.index.max()
    previous_period = latest_period - 1

    if previous_period not in monthly.index:
        return pd.DataFrame()

    comparison = pd.DataFrame({
        "Previous Period": monthly.loc[previous_period],
        "Latest Period": monthly.loc[latest_period]
    })

    comparison["Change"] = (
        comparison["Latest Period"]
        - comparison["Previous Period"]
    )

    comparison["Change (%)"] = (
        comparison["Change"]
        / comparison["Previous Period"].abs().replace(0, float("nan"))
    ) * 100

    total_change = comparison["Change"].sum()

    if total_change != 0:
        comparison["Contribution to Net Change (%)"] = (
            comparison["Change"] / total_change
        ) * 100
    else:
        comparison["Contribution to Net Change (%)"] = float("nan")

    return comparison.sort_values("Change")


def analyze_regional_contribution(df):
    return compare_dimension_periods(df, "Region")


def analyze_category_contribution(df):
    return compare_dimension_periods(df, "Category")


def analyze_product_contribution(df):
    return compare_dimension_periods(df, "Product Name")
