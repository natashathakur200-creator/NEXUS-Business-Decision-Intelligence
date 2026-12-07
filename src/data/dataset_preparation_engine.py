import pandas as pd


def prepare_dataset(df):
    data = df.copy()

    # Remove unnecessary spaces from column names.
    data.columns = [str(c).strip() for c in data.columns]

    # Remove completely empty rows and columns.
    data = data.dropna(how="all")
    data = data.dropna(axis=1, how="all")

    # Standardise text values without changing their meaning.
    for column in data.select_dtypes(include=["object"]).columns:
        data[column] = data[column].apply(
            lambda value: value.strip() if isinstance(value, str) else value
        )

    return data.reset_index(drop=True)


def convert_numeric_columns(df, columns):
    data = df.copy()

    for column in columns:
        if column in data.columns:
            data[column] = pd.to_numeric(
                data[column], errors="coerce"
            )

    return data


def convert_date_columns(df, columns):
    data = df.copy()

    for column in columns:
        if column in data.columns:
            data[column] = pd.to_datetime(
                data[column], errors="coerce"
            )

    return data


def prepare_scenario_dataset(df, numeric_columns=None, date_columns=None):
    data = prepare_dataset(df)

    if numeric_columns:
        data = convert_numeric_columns(data, numeric_columns)

    if date_columns:
        data = convert_date_columns(data, date_columns)

    return data
