
from src.data.data_validator import validate_scenario
from src.data.field_validator import validate_field_types


def generate_data_quality_report(df, scenario_id):
    """
    Combine general, scenario and field-level
    validation into one data quality report.
    """

    scenario_report = validate_scenario(df, scenario_id)

    field_report = validate_field_types(
        df,
        numeric_columns=[
            column for column in [
                "Sales", "Profit", "Quantity",
                "Discount", "MonthlyCharges",
                "TotalCharges", "AdSpend",
                "WebsiteVisits", "Income"
            ] if column in df.columns
        ],
        date_columns=[
            column for column in [
                "Order Date", "Ship Date",
                "Date received", "Date sent to company"
            ] if column in df.columns
        ]
    )

    return {
        "scenario": scenario_report["scenario_name"],
        "scenario_compatible": scenario_report["scenario_compatible"],
        "validation_status": scenario_report["validation_status"],
        "dataset_summary": {
            "rows": scenario_report["total_rows"],
            "columns": scenario_report["total_columns"],
            "missing_values": scenario_report["missing_values"],
            "duplicate_rows": scenario_report["duplicate_rows"]
        },
        "missing_required_columns": scenario_report[
            "missing_required_columns"
        ],
        "available_optional_columns": scenario_report[
            "available_optional_columns"
        ],
        "missing_optional_columns": scenario_report[
            "missing_optional_columns"
        ],
        "field_validation": field_report
    }
