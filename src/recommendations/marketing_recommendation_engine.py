def generate_marketing_recommendations(findings):
    recommendations = []

    for finding in findings:
        recommendations.append({
            "priority": finding.get("severity", "Review"),
            "area": finding.get("dimension", "Marketing performance"),
            "campaign_group": finding.get("group", "Not specified"),
            "evidence": finding.get("evidence", ""),
            "recommended_action": (
                "Review audience targeting, campaign messaging, "
                "channel selection and conversion journey before "
                "reallocating advertising budget."
            ),
            "monitoring_kpi": (
                "Conversion rate, advertising spend and cost per conversion"
            )
        })

    if not recommendations:
        recommendations.append({
            "priority": "Review",
            "area": "Marketing monitoring",
            "evidence": "No configured marketing warning was triggered.",
            "recommended_action": (
                "Continue monitoring campaign performance and validate "
                "conversion definitions and business objectives."
            ),
            "monitoring_kpi": "Conversion rate and cost per conversion"
        })

    return recommendations
