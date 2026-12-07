import pandas as pd


def profile_dataset(df):
    profile = []

    for column in df.columns:
        profile.append({
            "column": column,
            "data_type": str(df[column].dtype),
            "missing_values": int(df[column].isna().sum()),
            "missing_pct": round(df[column].isna().mean() * 100, 2),
            "unique_values": int(df[column].nunique(dropna=True))
        })

    return {
        "total_rows": len(df),
        "total_columns": len(df.columns),
        "duplicate_rows": int(df.duplicated().sum()),
        "column_profile": pd.DataFrame(profile)
    }


def identify_potential_id_columns(df):
    candidates = []

    for column in df.columns:
        name = str(column).lower()

        if (
            "id" in name
            or "identifier" in name
            or "number" in name
        ):
            candidates.append(column)

    return candidates
