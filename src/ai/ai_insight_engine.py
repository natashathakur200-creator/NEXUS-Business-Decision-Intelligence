import json


def prepare_ai_context(report):
    """Convert the executive report into a compact AI input."""

    def make_serializable(value):
        if hasattr(value, "to_dict"):
            return value.to_dict(orient="records")
        if hasattr(value, "item"):
            return value.item()
        if isinstance(value, dict):
            return {
                str(k): make_serializable(v)
                for k, v in value.items()
            }
        if isinstance(value, (list, tuple)):
            return [make_serializable(v) for v in value]
        return value

    return json.dumps(
        make_serializable(report),
        ensure_ascii=False,
        default=str
    )


def build_ai_instruction():
    return """
You are NEXUS, a business decision intelligence assistant.

Analyse only the evidence supplied in the report.

Your responsibilities:
1. Explain the key business performance findings.
2. Identify where the issue is concentrated.
3. Distinguish observed facts from possible explanations.
4. Highlight risks and data limitations.
5. Suggest practical management actions.
6. Recommend measurable monitoring KPIs.

Strict rules:
- Never invent numbers, metrics or findings.
- Never describe correlation as proven causation.
- Do not claim a prediction is certain.
- Do not recommend actions unsupported by the available evidence.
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

    return f"{instruction}\n\nANALYTICAL REPORT:\n{context}"
