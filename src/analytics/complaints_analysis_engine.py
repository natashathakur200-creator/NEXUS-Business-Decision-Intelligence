from collections import Counter
import pandas as pd


REQUIRED_COLUMNS = ["Complaint ID", "Product"]

STREAM_COLUMNS = [
    "Complaint ID",
    "Date received",
    "Product",
    "Issue",
    "Company",
    "State",
    "Submitted via",
    "Timely response?"
]

DIMENSIONS = [
    "Product",
    "Issue",
    "Company",
    "State",
    "Submitted via"
]


def load_complaints_data(file_path, chunksize=200000):
    """Legacy loader for smaller datasets only."""
    chunks = []

    for chunk in pd.read_csv(
        file_path,
        chunksize=chunksize,
        low_memory=False
    ):
        chunks.append(chunk)

    if not chunks:
        return pd.DataFrame()

    return pd.concat(chunks, ignore_index=True)


def analyze_complaint_overview(df):
    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]

    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    return {
        "total_complaints": int(len(df)),
        "unique_complaints": int(df["Complaint ID"].nunique()),
        "products_covered": int(df["Product"].nunique()),
        "missing_product_values": int(df["Product"].isna().sum())
    }


def analyze_complaints_by_dimension(df, dimension):
    if dimension not in df.columns:
        return pd.DataFrame()

    result = (
        df.groupby(dimension, dropna=False)
        .agg(Complaint_Count=("Complaint ID", "count"))
        .reset_index()
        .sort_values("Complaint_Count", ascending=False)
    )

    result["Complaint_Share_Pct"] = (
        result["Complaint_Count"] / max(len(df), 1) * 100
    ).round(2)

    return result


def analyze_complaints_by_product(df):
    return analyze_complaints_by_dimension(df, "Product")


def analyze_complaints_by_issue(df):
    return analyze_complaints_by_dimension(df, "Issue")


def analyze_complaints_by_company(df):
    return analyze_complaints_by_dimension(df, "Company")


def analyze_complaints_by_state(df):
    return analyze_complaints_by_dimension(df, "State")


def analyze_complaints_by_channel(df):
    return analyze_complaints_by_dimension(df, "Submitted via")


def analyze_complaint_response_timeliness(df):
    if "Timely response?" not in df.columns:
        return pd.DataFrame()

    data = df["Timely response?"].value_counts(
        dropna=False
    ).reset_index()

    data.columns = ["Response_Status", "Complaint_Count"]

    data["Share_Pct"] = (
        data["Complaint_Count"] / max(len(df), 1) * 100
    ).round(2)

    return data


def analyze_complaint_trends(df):
    if "Date received" not in df.columns:
        return pd.DataFrame()

    data = df[["Date received", "Complaint ID"]].copy()
    data["Date received"] = pd.to_datetime(
        data["Date received"], errors="coerce"
    )
    data = data.dropna(subset=["Date received"])
    data["Month"] = data["Date received"].dt.to_period("M")

    return (
        data.groupby("Month")
        .size()
        .reset_index(name="Complaint_Count")
        .sort_values("Month")
    )


def _counts_to_dataframe(counter, dimension, total):
    result = pd.DataFrame(
        counter.items(),
        columns=[dimension, "Complaint_Count"]
    )

    if result.empty:
        return result

    result["Complaint_Share_Pct"] = (
        result["Complaint_Count"] / max(total, 1) * 100
    ).round(2)

    return result.sort_values(
        "Complaint_Count", ascending=False
    ).reset_index(drop=True)


def run_complaints_analysis_from_csv(
    file_path,
    chunksize=200000
):
    """
    Process a large complaints CSV incrementally.
    Does not concatenate or retain the full dataset in memory.
    """

    counters = {dimension: Counter() for dimension in DIMENSIONS}
    monthly_counts = Counter()
    response_counts = Counter()

    total_rows = 0
    complaint_ids_present = 0
    missing_products = 0
    valid_dates = 0

    reader = pd.read_csv(
        file_path,
        usecols=lambda column: column in STREAM_COLUMNS,
        chunksize=chunksize,
        low_memory=False,
        encoding="utf-8-sig"
    )

    first_chunk = True

    for chunk_number, chunk in enumerate(reader, start=1):

        if first_chunk:
            missing = [
                column for column in REQUIRED_COLUMNS
                if column not in chunk.columns
            ]

            if missing:
                raise ValueError(
                    f"Complaints dataset is missing columns: {missing}"
                )

            first_chunk = False

        total_rows += len(chunk)
        complaint_ids_present += int(
            chunk["Complaint ID"].notna().sum()
        )
        missing_products += int(
            chunk["Product"].isna().sum()
        )

        for dimension in DIMENSIONS:
            if dimension in chunk.columns:
                values = chunk[dimension].fillna("Unknown").astype(str)
                counters[dimension].update(values.value_counts().to_dict())

        if "Timely response?" in chunk.columns:
            responses = (
                chunk["Timely response?"]
                .fillna("Unknown")
                .astype(str)
                .str.strip()
                .str.title()
            )
            response_counts.update(responses.value_counts().to_dict())

        if "Date received" in chunk.columns:
            dates = pd.to_datetime(
                chunk["Date received"],
                errors="coerce"
            )
            dates = dates.dropna()

            valid_dates += len(dates)

            months = dates.dt.to_period("M")
            monthly_counts.update(months.value_counts().to_dict())

        print(
            f"Processed chunk {chunk_number:,} | "
            f"Records processed: {total_rows:,}",
            flush=True
        )

    if first_chunk:
        raise ValueError("The complaints dataset is empty.")

    trends = pd.DataFrame(
        [
            {"Month": month, "Complaint_Count": count}
            for month, count in sorted(monthly_counts.items())
        ]
    )

    response_data = pd.DataFrame(
        response_counts.items(),
        columns=["Response_Status", "Complaint_Count"]
    )

    if not response_data.empty:
        response_data["Share_Pct"] = (
            response_data["Complaint_Count"]
            / max(total_rows, 1) * 100
        ).round(2)

    overview = {
        "total_complaints": total_rows,
        "unique_complaints": None,
        "complaint_ids_present": complaint_ids_present,
        "unique_complaints_note": (
            "Exact distinct ID count has not been calculated "
            "during streaming."
        ),
        "products_covered": len(counters["Product"]),
        "missing_product_values": missing_products,
        "records_with_valid_dates": valid_dates
    }

    return {
        "scenario": "Increase in Customer Complaints",
        "overview": overview,
        "product_analysis": _counts_to_dataframe(
            counters["Product"], "Product", total_rows
        ),
        "issue_analysis": _counts_to_dataframe(
            counters["Issue"], "Issue", total_rows
        ),
        "company_analysis": _counts_to_dataframe(
            counters["Company"], "Company", total_rows
        ),
        "state_analysis": _counts_to_dataframe(
            counters["State"], "State", total_rows
        ),
        "channel_analysis": _counts_to_dataframe(
            counters["Submitted via"], "Submitted via", total_rows
        ),
        "response_timeliness": response_data,
        "monthly_trends": trends
    }


def run_complaints_analysis(df):
    return {
        "scenario": "Increase in Customer Complaints",
        "overview": analyze_complaint_overview(df),
        "product_analysis": analyze_complaints_by_product(df),
        "issue_analysis": analyze_complaints_by_issue(df),
        "company_analysis": analyze_complaints_by_company(df),
        "state_analysis": analyze_complaints_by_state(df),
        "channel_analysis": analyze_complaints_by_channel(df),
        "response_timeliness": analyze_complaint_response_timeliness(df),
        "monthly_trends": analyze_complaint_trends(df)
    }
