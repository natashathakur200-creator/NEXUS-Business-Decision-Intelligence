from src.scenario_engine import run_scenario_analysis
from src.reporting.executive_report_engine import build_executive_report
from src.analytics.parameter_applicability_engine import assess_parameter_applicability
from src.ai.ai_insight_engine import build_ai_prompt
from src.ai.gemini_client import generate_gemini_insights
from src.ai.ai_response_validator import prepare_ai_output


def run_nexus_decision_engine(df, scenario_id, use_ai=False):
    # Step 1: Check which analytical dimensions apply.
    applicability = assess_parameter_applicability(df)

    # Step 2: Run the selected business scenario.
    results = run_scenario_analysis(df, scenario_id)

    # Step 3: Build the executive report.
    report = build_executive_report(results)
    report["parameter_applicability"] = applicability

    output = {
        "report": report,
        "ai_insights": None,
        "ai_validation": None
    }

    # Step 4: Generate AI interpretation only when requested.
    if use_ai:
        prompt = build_ai_prompt(report)
        response = generate_gemini_insights(prompt)
        validated = prepare_ai_output(response)

        output["ai_insights"] = validated["response"]
        output["ai_validation"] = validated["validation"]
        output["approval_status"] = validated["approval_status"]
    else:
        output["approval_status"] = "Awaiting optional AI interpretation"

    return output
