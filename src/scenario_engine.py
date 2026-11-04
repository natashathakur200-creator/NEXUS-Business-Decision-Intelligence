from src.analytics.sales_analysis_engine import run_sales_analysis
from src.analytics.churn_analysis_engine import run_churn_analysis
from src.analytics.complaints_analysis_engine import run_complaints_analysis
from src.analytics.marketing_analysis_engine import run_marketing_analysis

from src.diagnostics.churn_diagnostic_engine import diagnose_churn
from src.diagnostics.complaint_diagnostic_engine import diagnose_complaints
from src.diagnostics.marketing_diagnostic_engine import diagnose_marketing_performance

from src.recommendations.churn_recommendation_engine import generate_churn_recommendations
from src.recommendations.complaint_recommendation_engine import generate_complaint_recommendations
from src.recommendations.marketing_recommendation_engine import generate_marketing_recommendations


SCENARIO_MAP = {
    "S01": "Sales / Revenue Decline",
    "S02": "Customer Churn",
    "S03": "Increase in Customer Complaints",
    "S04": "Marketing Performance Analysis"
}


def run_scenario_analysis(df, scenario_id):
    if scenario_id not in SCENARIO_MAP:
        raise ValueError(f"Unsupported scenario: {scenario_id}")

    if scenario_id == "S01":
        return run_sales_analysis(df)

    if scenario_id == "S02":
        results = run_churn_analysis(df)
        findings = diagnose_churn(df)
        results["diagnostics"] = findings
        results["recommendations"] = generate_churn_recommendations(
            results["overview"], findings
        )
        return results

    if scenario_id == "S03":
        results = run_complaints_analysis(df)
        findings = diagnose_complaints(df)
        results["diagnostics"] = findings
        results["recommendations"] = generate_complaint_recommendations(
            findings
        )
        return results

    if scenario_id == "S04":
        results = run_marketing_analysis(df)
        findings = diagnose_marketing_performance(df)
        results["diagnostics"] = findings
        results["recommendations"] = generate_marketing_recommendations(
            findings
        )
        return results
