
import numpy as np
import pandas as pd


def forecast_sales(df, forecast_months=3):
    """
    Create an exploratory linear-trend sales forecast.

    Requires Order Date and Sales.
    Requires at least 6 consecutive months of observations.

    Forecasts are estimates, not guaranteed outcomes.
    """

    if forecast_months < 1 or forecast_months > 12:
        raise ValueError("Forecast horizon must be between 1 and 12 months.")

    required = ["Order Date", "Sales"]
    missing = [c for c in required if c not in df.columns]

    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    data = df[required].copy()

    data["Order Date"] = pd.to_datetime(
        data["Order Date"], errors="coerce"
    )
    data["Sales"] = pd.to_numeric(
        data["Sales"], errors="coerce"
    )

    data = data.dropna(subset=required)

    if data.empty:
        raise ValueError("No valid date and sales records found.")

    data["Month"] = data["Order Date"].dt.to_period("M")

    monthly = (
        data.groupby("Month")["Sales"]
        .sum()
        .sort_index()
    )

    # Require consecutive calendar months.
    expected_months = pd.period_range(
        monthly.index.min(),
        monthly.index.max(),
        freq="M"
    )

    if not monthly.index.equals(expected_months):
        return {
            "status": "Insufficient continuous monthly data",
            "message": (
                "Some calendar months are missing. "
                "Check dataset coverage before forecasting."
            ),
            "historical": monthly
        }

    if len(monthly) < 6:
        return {
            "status": "Insufficient data",
            "message": "At least 6 consecutive months are required.",
            "historical": monthly
        }

    # Fit a simple linear trend.
    x = np.arange(len(monthly))
    y = monthly.to_numpy(dtype=float)

    slope, intercept = np.polyfit(x, y, 1)

    forecast_x = np.arange(
        len(monthly),
        len(monthly) + forecast_months
    )

    predictions = slope * forecast_x + intercept

    future_months = pd.period_range(
        monthly.index[-1] + 1,
        periods=forecast_months,
        freq="M"
    )

    forecast = pd.DataFrame({
        "Month": future_months.astype(str),
        "Forecast Sales": predictions
    })

    forecast["Forecast Sales"] = (
        forecast["Forecast Sales"].clip(lower=0)
    )

    return {
        "status": "Completed",
        "method": "Linear Regression",
        "historical_months": len(monthly),
        "forecast_horizon_months": forecast_months,
        "historical": monthly,
        "forecast": forecast,
        "limitations": [
            "This is an exploratory linear-trend forecast.",
            "It does not model seasonality.",
            "It assumes the historical trend continues.",
            "Forecast accuracy has not yet been validated."
        ]
    }
