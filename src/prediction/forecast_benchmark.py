
import numpy as np
import pandas as pd


def compare_forecast_models(df, test_months=3):
    """Compare linear regression with a naïve sales forecast."""

    required = ["Order Date", "Sales"]
    missing = [c for c in required if c not in df.columns]

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    if test_months < 1:
        raise ValueError("Test months must be at least 1.")

    data = df[required].copy()
    data["Order Date"] = pd.to_datetime(
        data["Order Date"], errors="coerce"
    )
    data["Sales"] = pd.to_numeric(
        data["Sales"], errors="coerce"
    )
    data = data.dropna(subset=required)

    data["Month"] = data["Order Date"].dt.to_period("M")
    monthly = data.groupby("Month")["Sales"].sum().sort_index()

    expected = pd.period_range(
        monthly.index.min(), monthly.index.max(), freq="M"
    )

    if not monthly.index.equals(expected):
        raise ValueError("Continuous monthly data is required.")

    if len(monthly) <= test_months + 2:
        raise ValueError("Not enough historical months.")

    train = monthly.iloc[:-test_months]
    actual = monthly.iloc[-test_months:]

    x_train = np.arange(len(train))
    slope, intercept = np.polyfit(
        x_train, train.to_numpy(dtype=float), 1
    )

    x_test = np.arange(len(train), len(monthly))

    linear_predictions = slope * x_test + intercept

    naive_predictions = np.repeat(
        float(train.iloc[-1]), test_months
    )

    def calculate_metrics(predictions):
        errors = actual.to_numpy(dtype=float) - predictions

        return {
            "MAE": float(np.mean(np.abs(errors))),
            "RMSE": float(np.sqrt(np.mean(errors ** 2)))
        }

    linear_metrics = calculate_metrics(linear_predictions)
    naive_metrics = calculate_metrics(naive_predictions)

    comparison = pd.DataFrame({
        "Month": actual.index.astype(str),
        "Actual Sales": actual.to_numpy(),
        "Linear Regression": linear_predictions,
        "Naive Forecast": naive_predictions
    })

    winner = (
        "Linear Regression"
        if linear_metrics["MAE"] < naive_metrics["MAE"]
        else "Naive Forecast"
        if naive_metrics["MAE"] < linear_metrics["MAE"]
        else "Tie"
    )

    return {
        "linear_regression": linear_metrics,
        "naive_forecast": naive_metrics,
        "benchmark_winner": winner,
        "comparison": comparison
    }
