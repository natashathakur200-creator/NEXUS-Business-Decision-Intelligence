def generate_complaint_recommendations(findings):
    recommendations = []

    action_map = {
        "Product complaint concentration": (
            "Review the product's service quality, recurring issues, "
            "and customer feedback."
        ),
        "Untimely response rate": (
            "Review complaint handling capacity, response workflows, "
            "and escalation procedures."
        ),
        "Monthly complaint increase": (
            "Investigate the increase by product, issue, company, "
            "and submission channel."
        )
    }

    for finding in findings:
        rule = finding.get("rule", "Complaint pattern")
        recommendations.append({
            "priority": finding.get("severity", "Review"),
            "area": rule,
            "evidence": finding.get("evidence", ""),
            "recommended_action": action_map.get(
                rule,
                "Investigate the pattern and validate its business impact."
            ),
            "monitoring_kpi": "Monthly complaint volume and response timeliness"
        })

    if not recommendations:
        recommendations.append({
            "priority": "Review",
            "area": "Complaint monitoring",
            "evidence": "No configured complaint warning threshold was triggered.",
            "recommended_action": (
                "Continue monitoring complaint volume and investigate "
                "emerging patterns."
            ),
            "monitoring_kpi": "Monthly complaint volume"
        })

    return recommendations
