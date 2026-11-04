import pandas as pd


def assess_forecasting_readiness(
    df,
    date_column,
    metric_column,
    minimum_periods=6
):
    if date_column not in df.columns:
        return {
            "status": "Not applicable",
            "reason": f"Date field '{date_column}' is missing."
        }

    if metric_column not in df.columns:
        return {
            "status": "Not applicable",
            "reason": f"Metric field '{metric_column}' is missing."
        }

    data = df[[date_column, metric_column]].copy()

    data[date_column] = pd.to_datetime(
        data[date_column], errors="coerce"
    )
    data[metric_column] = pd.to_numeric(
        data[metric_column], errors="coerce"
    )

    data = data.dropna()

    if data.empty:
        return {
            "status": "Not applicable",
            "reason": "No valid date and metric records were found."
        }

    monthly = data.set_index(date_column).resample("ME")[metric_column].sum()
    valid_periods = int(monthly.notna().sum())

    if valid_periods < minimum_periods:
        return {
            "status": "Insufficient data",
            "available_periods": valid_periods,
            "required_periods": minimum_periods,
            "reason": "More historical periods are needed."
        }

    return {
        "status": "Potentially applicable",
        "available_periods": valid_periods,
        "required_periods": minimum_periods,
        "reason": (
            "Minimum historical periods are available. "
            "Forecast quality still requires model validation."
        )
    }
