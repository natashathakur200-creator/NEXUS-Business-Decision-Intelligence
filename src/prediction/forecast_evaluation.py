
import numpy as np
import pandas as pd


def evaluate_sales_forecast(df, test_months=3):
    """
    Evaluate a linear-trend model using chronological
    holdout testing.

    The final test_months are excluded from model training.
    """

    if test_months < 1:
        raise ValueError("Test months must be at least 1.")

    required = ["Order Date", "Sales"]
    missing = [c for c in required if c not in df.columns]

    if missing:
        raise ValueError(f"Missing columns: {missing}")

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
        monthly.index.min(),
        monthly.index.max(),
        freq="M"
    )

    if not monthly.index.equals(expected):
        raise ValueError(
            "Missing calendar months. Evaluation requires "
            "a continuous monthly series."
        )

    if len(monthly) <= test_months + 2:
        raise ValueError("Not enough history for holdout evaluation.")

    train = monthly.iloc[:-test_months]
    actual = monthly.iloc[-test_months:]

    x_train = np.arange(len(train))
    y_train = train.to_numpy(dtype=float)

    slope, intercept = np.polyfit(x_train, y_train, 1)

    x_test = np.arange(len(train), len(monthly))
    predictions = slope * x_test + intercept

    comparison = pd.DataFrame({
        "Month": actual.index.astype(str),
        "Actual Sales": actual.to_numpy(),
        "Predicted Sales": predictions
    })

    errors = (
        comparison["Actual Sales"]
        - comparison["Predicted Sales"]
    )

    mae = float(np.mean(np.abs(errors)))
    rmse = float(np.sqrt(np.mean(errors ** 2)))

    non_zero = comparison["Actual Sales"] != 0

    mape = None

    if non_zero.any():
        mape = float(
            np.mean(
                np.abs(
                    errors[non_zero]
                    / comparison.loc[non_zero, "Actual Sales"]
                )
            ) * 100
        )

    return {
        "method": "Linear Regression",
        "training_months": len(train),
        "testing_months": len(actual),
        "MAE": mae,
        "RMSE": rmse,
        "MAPE (%)": mape,
        "comparison": comparison
    }
