import pandas as pd


def validate_dataset(df, required_columns=None):
    """
    Validate an uploaded business dataset.

    This function inspects data quality without
    deleting or modifying any records.
    """

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a Pandas DataFrame.")

    required_columns = required_columns or []

    # Basic dataset information
    report = {
        "total_rows": int(len(df)),
        "total_columns": int(len(df.columns)),
        "missing_values": int(df.isnull().sum().sum()),
        "duplicate_rows": int(df.duplicated().sum()),
        "empty_columns": [],
        "missing_required_columns": [],
        "column_details": {},
        "validation_status": "Passed"
    }

    # Check empty columns
    for column in df.columns:
        if df[column].isna().all():
            report["empty_columns"].append(str(column))

    # Check required columns
    report["missing_required_columns"] = [
        column for column in required_columns
        if column not in df.columns
    ]

    # Inspect each column
    for column in df.columns:
        report["column_details"][str(column)] = {
            "data_type": str(df[column].dtype),
            "missing_count": int(df[column].isnull().sum()),
            "unique_values": int(df[column].nunique())
        }

    # Determine validation status
    if report["missing_required_columns"]:
        report["validation_status"] = "Failed"

    elif report["missing_values"] > 0 or report["duplicate_rows"] > 0:
        report["validation_status"] = "Warning"

    return report
