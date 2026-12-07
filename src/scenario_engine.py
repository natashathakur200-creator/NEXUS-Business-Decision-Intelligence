
from pathlib import Path

# Scenario analysis engines
from src.analytics.sales_analysis_engine import run_sales_analysis
from src.analytics.churn_analysis_engine import run_churn_analysis
from src.analytics.complaints_analysis_engine import (
    run_complaints_analysis,
    run_complaints_analysis_from_csv
)
from src.analytics.marketing_analysis_engine import run_marketing_analysis

# Diagnostic engines
from src.diagnostics.churn_diagnostic_engine import diagnose_churn
from src.diagnostics.complaint_diagnostic_engine import (
    diagnose_complaints,
    diagnose_complaint_summary
)
from src.diagnostics.marketing_diagnostic_engine import (
    diagnose_marketing_performance
)

# Recommendation engines
from src.recommendations.churn_recommendation_engine import (
    generate_churn_recommendations
)
from src.recommendations.complaint_recommendation_engine import (
    generate_complaint_recommendations
)
from src.recommendations.marketing_recommendation_engine import (
    generate_marketing_recommendations
)


# --------------------------------------------------
# NEXUS SCENARIO REGISTRY
# --------------------------------------------------

SCENARIO_MAP = {
    "S01": "Sales / Revenue Decline",
    "S02": "Customer Churn",
    "S03": "Increase in Customer Complaints",
    "S04": "Marketing Performance Analysis"
}


# --------------------------------------------------
# STANDARD SCENARIO EXECUTION
# --------------------------------------------------

def run_scenario_analysis(df, scenario_id):
    """
    Central coordinator for all four NEXUS scenarios.

    Executes:
    1. Business analytics
    2. Diagnostic analysis
    3. Management recommendations

    Returns a consolidated result dictionary.
    """

    if scenario_id not in SCENARIO_MAP:
        raise ValueError(
            f"Unsupported scenario: {scenario_id}"
        )

    # ----------------------------------------------
    # S01: SALES / REVENUE DECLINE
    # ----------------------------------------------

    if scenario_id == "S01":
        results = run_sales_analysis(df)

        # Sales engine already generates its
        # management recommendations.
        results["diagnostics"] = results.get(
            "diagnostics", []
        )

        results["management_recommendations"] = (
            results.get("management_recommendations", [])
        )

        # Common recommendation key for reporting
        results["recommendations"] = (
            results["management_recommendations"]
        )

        return results

    # ----------------------------------------------
    # S02: CUSTOMER CHURN
    # ----------------------------------------------

    if scenario_id == "S02":
        results = run_churn_analysis(df)

        findings = diagnose_churn(df)

        results["diagnostics"] = findings

        recommendations = generate_churn_recommendations(
            results.get("overview", {}),
            findings
        )

        results["recommendations"] = recommendations
        results["management_recommendations"] = recommendations

        return results

    # ----------------------------------------------
    # S03: CUSTOMER COMPLAINTS
    # ----------------------------------------------

    if scenario_id == "S03":
        results = run_complaints_analysis(df)

        findings = diagnose_complaints(df)

        results["diagnostics"] = findings

        recommendations = generate_complaint_recommendations(
            findings
        )

        results["recommendations"] = recommendations
        results["management_recommendations"] = recommendations

        return results

    # ----------------------------------------------
    # S04: MARKETING PERFORMANCE
    # ----------------------------------------------

    if scenario_id == "S04":
        results = run_marketing_analysis(df)

        findings = diagnose_marketing_performance(df)

        results["diagnostics"] = findings

        # Pass complete analytical results so the
        # recommendation engine can evaluate
        # channels, campaign types and platforms.
        recommendations = generate_marketing_recommendations(
            findings,
            results
        )

        results["recommendations"] = recommendations
        results["management_recommendations"] = recommendations

        return results

    raise ValueError(
        f"Scenario execution failed: {scenario_id}"
    )


# --------------------------------------------------
# LARGE DATASET FILE-BASED EXECUTION
# --------------------------------------------------

def run_scenario_analysis_from_file(
    file_path,
    scenario_id,
    chunksize=200000
):
    """
    File-based processing for large complaint datasets.

    Currently supports S03 using chunk processing.
    """

    if scenario_id != "S03":
        raise ValueError(
            "File-based streaming is currently supported only for S03."
        )

    path = Path(file_path)

    if not path.is_file():
        raise FileNotFoundError(
            f"Dataset not found: {path}"
        )

    results = run_complaints_analysis_from_csv(
        path,
        chunksize=chunksize
    )

    findings = diagnose_complaint_summary(results)

    results["diagnostics"] = findings

    recommendations = generate_complaint_recommendations(
        findings
    )

    results["recommendations"] = recommendations
    results["management_recommendations"] = recommendations

    return results
