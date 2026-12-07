
import pandas as pd


def validate_field_types(df, numeric_columns=None, date_columns=None):
    """
    Check whether selected numerical and date columns
    can be interpreted correctly.

    Original dataset is not modified.
    """

    numeric_columns = numeric_columns or []
    date_columns = date_columns or []

    report = {
        "numeric_checks": {},
        "date_checks": {},
        "warnings": []
    }

    # Numerical field checks
    for column in numeric_columns:
        if column not in df.columns:
            report["numeric_checks"][column] = {
                "status": "Not available"
            }
            continue

        converted = pd.to_numeric(df[column], errors="coerce")

        invalid_count = int(
            (df[column].notna() & converted.isna()).sum()
        )

        report["numeric_checks"][column] = {
            "status": "Passed" if invalid_count == 0 else "Warning",
            "invalid_values": invalid_count,
            "minimum": (
                float(converted.min())
                if converted.notna().any() else None
            ),
            "maximum": (
                float(converted.max())
                if converted.notna().any() else None
            )
        }

        if invalid_count:
            report["warnings"].append(
                f"{column}: {invalid_count} invalid numerical values."
            )

    # Date field checks
    for column in date_columns:
        if column not in df.columns:
            report["date_checks"][column] = {
                "status": "Not available"
            }
            continue

        converted = pd.to_datetime(
            df[column],
            errors="coerce"
        )

        invalid_count = int(
            (df[column].notna() & converted.isna()).sum()
        )

        report["date_checks"][column] = {
            "status": "Passed" if invalid_count == 0 else "Warning",
            "invalid_dates": invalid_count,
            "earliest_date": (
                str(converted.min())
                if converted.notna().any() else None
            ),
            "latest_date": (
                str(converted.max())
                if converted.notna().any() else None
            )
        }

        if invalid_count:
            report["warnings"].append(
                f"{column}: {invalid_count} invalid dates."
            )

    return report
