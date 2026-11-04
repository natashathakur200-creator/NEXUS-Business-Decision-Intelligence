REQUIRED_SECTIONS = [
    "Executive Summary",
    "Key Findings",
    "Possible Contributing Factors",
    "Business Risks",
    "Recommended Management Actions",
    "Monitoring KPIs",
    "Limitations and Assumptions"
]


def validate_ai_response(response):
    if not isinstance(response, str) or not response.strip():
        return {
            "valid": False,
            "missing_sections": REQUIRED_SECTIONS,
            "message": "AI response is empty or invalid."
        }

    missing = [
        section for section in REQUIRED_SECTIONS
        if section.lower() not in response.lower()
    ]

    return {
        "valid": len(missing) == 0,
        "missing_sections": missing,
        "message": (
            "All required sections are present."
            if not missing
            else "AI response requires review."
        ),
        "human_review_required": True
    }


def prepare_ai_output(response):
    validation = validate_ai_response(response)

    return {
        "response": response,
        "validation": validation,
        "approval_status": "Pending human review"
    }
