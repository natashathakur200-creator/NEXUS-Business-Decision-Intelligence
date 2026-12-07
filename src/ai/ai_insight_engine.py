import json
import pandas as pd


def compact_value(value, depth=0):
    """Keep AI context small while preserving important analytical evidence."""

    if depth >= 5:
        return "[Detail omitted: maximum nesting reached]"

    if isinstance(value, pd.DataFrame):
        return {
            "type": "analytical_table",
            "total_rows": len(value),
            "columns": list(value.columns),
            "sample_rows": value.head(8).to_dict(orient="records"),
            "note": "Only the first 8 rows are supplied as examples."
        }

    if isinstance(value, pd.Series):
        return compact_value(value.to_dict(), depth + 1)

    if isinstance(value, dict):
        result = {}
        for index, (key, item) in enumerate(value.items()):
            if index >= 30:
                result["_note"] = "Additional fields omitted to control prompt size."
                break
            result[str(key)] = compact_value(item, depth + 1)
        return result

    if isinstance(value, (list, tuple)):
        result = [compact_value(item, depth + 1) for item in value[:10]]
        if len(value) > 10:
            result.append(
                f"[{len(value) - 10} additional items omitted]"
            )
        return result

    if hasattr(value, "item"):
        try:
            return value.item()
        except (ValueError, TypeError):
            pass

    if value is None or isinstance(value, (str, int, float, bool)):
        return value

    return str(value)[:500]


def prepare_ai_context(report):
    """Prepare a compact, evidence-based executive summary for Gemini."""

    context = {
        "project": report.get("project"),
        "scenario": report.get("scenario"),
        "generated_at": report.get("generated_at"),
        "executive_summary": report.get("executive_summary", {}),
        "analytical_results": report.get("analytical_results", {}),
        "diagnostic_findings": report.get("diagnostic_findings", []),
        "management_recommendations": report.get(
            "management_recommendations", []
        ),
        "governance": report.get("governance", {})
    }

    return json.dumps(
        compact_value(context),
        ensure_ascii=False,
        default=str
    )


def build_ai_instruction():
    return """
You are NEXUS, a business decision intelligence assistant.

Analyse only the evidence supplied in the report.

Your responsibilities:
1. Explain key business performance findings.
2. Identify where issues are concentrated.
3. Distinguish observed facts from possible explanations.
4. Highlight business risks and data limitations.
5. Suggest practical management actions.
6. Recommend measurable monitoring KPIs.

Strict rules:
- Never invent numbers, metrics or findings.
- Never describe correlation as proven causation.
- Never treat sample rows as complete population evidence.
- Do not claim a prediction is certain.
- Do not recommend actions unsupported by available evidence.
- Clearly disclose missing data and analytical limitations.
- Use concise, professional language suitable for senior management.
- Human management review is always required.

Structure your response:
1. Executive Summary
2. Key Findings
3. Possible Contributing Factors
4. Business Risks
5. Recommended Management Actions
6. Monitoring KPIs
7. Limitations and Assumptions
"""


def build_ai_prompt(report):
    context = prepare_ai_context(report)
    instruction = build_ai_instruction()
    return f"{instruction}\n\nCOMPACT ANALYTICAL REPORT:\n{context}"
