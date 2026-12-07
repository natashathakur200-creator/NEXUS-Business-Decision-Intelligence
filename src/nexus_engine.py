import pandas as pd

from src.scenario_engine import (
    run_scenario_analysis,
    run_scenario_analysis_from_file
)
from src.reporting.executive_report_engine import build_executive_report
from src.analytics.parameter_applicability_engine import assess_parameter_applicability
from src.ai.ai_insight_engine import build_ai_prompt
from src.ai.gemini_client import generate_gemini_insights
from src.ai.ai_response_validator import prepare_ai_output


def _build_nexus_output(results, applicability, use_ai=False):
    """Build the business report independently of optional AI interpretation."""

    report = build_executive_report(results)
    report["parameter_applicability"] = applicability

    output = {
        "report": report,
        "ai_insights": None,
        "ai_validation": None,
        "ai_error": None
    }

    if not use_ai:
        output["approval_status"] = "Awaiting optional AI interpretation"
        return output

    prompt = build_ai_prompt(report)

    try:
        response = generate_gemini_insights(prompt)
    except RuntimeError as exc:
        output["ai_error"] = str(exc)
        output["approval_status"] = "AI unavailable - human review required"
        return output

    validated = prepare_ai_output(response)

    output["ai_insights"] = validated["response"]
    output["ai_validation"] = validated["validation"]
    output["approval_status"] = validated["approval_status"]

    return output


def run_nexus_decision_engine(df, scenario_id, use_ai=False):
    """Run NEXUS using an already-loaded DataFrame."""

    applicability = assess_parameter_applicability(df)
    results = run_scenario_analysis(df, scenario_id)

    return _build_nexus_output(
        results,
        applicability,
        use_ai
    )


def run_nexus_decision_engine_from_file(
    file_path,
    scenario_id,
    use_ai=False,
    chunksize=200000
):
    """Run NEXUS on a large CSV without loading it all into memory."""

    if scenario_id != "S03":
        raise ValueError(
            "File-based streaming is currently supported only for S03."
        )

    columns = pd.read_csv(
        file_path,
        nrows=0,
        encoding="utf-8-sig"
    ).columns

    applicability = assess_parameter_applicability(
        columns=columns
    )

    results = run_scenario_analysis_from_file(
        file_path,
        scenario_id,
        chunksize=chunksize
    )

    return _build_nexus_output(
        results,
        applicability,
        use_ai
    )
