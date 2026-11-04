
import pandas as pd


def detect_sales_anomalies(df):
    """
    Identify unusually high or low sales records
    using the Interquartile Range (IQR) method.
    """

    if "Sales" not in df.columns:
        raise ValueError("Sales column is required.")

    data = df.copy()
    data["Sales"] = pd.to_numeric(
        data["Sales"], errors="coerce"
    )

    valid_sales = data["Sales"].dropna()

    if len(valid_sales) < 4:
        return {
            "status": "Insufficient data",
            "anomaly_count": 0,
            "anomalies": pd.DataFrame()
        }

    q1 = valid_sales.quantile(0.25)
    q3 = valid_sales.quantile(0.75)
    iqr = q3 - q1

    lower_bound = q1 - (1.5 * iqr)
    upper_bound = q3 + (1.5 * iqr)

    data["Anomaly Status"] = "Normal"

    data.loc[
        data["Sales"] < lower_bound, "Anomaly Status"
    ] = "Unusually Low"

    data.loc[
        data["Sales"] > upper_bound, "Anomaly Status"
    ] = "Unusually High"

    anomalies = data[
        data["Anomaly Status"] != "Normal"
    ].copy()

    return {
        "status": "Completed",
        "q1": float(q1),
        "q3": float(q3),
        "iqr": float(iqr),
        "lower_bound": float(lower_bound),
        "upper_bound": float(upper_bound),
        "anomaly_count": int(len(anomalies)),
        "anomalies": anomalies
    }
