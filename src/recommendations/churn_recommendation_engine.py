def generate_churn_recommendations(overview, diagnostic_findings):
    recommendations = []

    churn_rate = overview.get("churn_rate_pct")

    if churn_rate is not None:
        if churn_rate >= 40:
            recommendations.append({
                "priority": "High",
                "area": "Customer retention",
                "finding": f"Overall churn rate is {churn_rate}%.",
                "action": (
                    "Review customer exit patterns and prioritise "
                    "retention outreach for at-risk customer groups."
                ),
                "monitoring_kpi": "Monthly customer churn rate"
            })
        elif churn_rate >= 25:
            recommendations.append({
                "priority": "Medium",
                "area": "Customer retention",
                "finding": f"Overall churn rate is {churn_rate}%.",
                "action": (
                    "Investigate the customer segments contributing "
                    "most to churn and review retention initiatives."
                ),
                "monitoring_kpi": "Monthly customer churn rate"
            })

    for finding in diagnostic_findings:
        recommendations.append({
            "priority": finding.get("severity", "Review"),
            "area": finding.get("dimension", "Customer segment"),
            "finding": finding.get("evidence", "Churn pattern identified."),
            "action": (
                "Investigate customer feedback, service experience, "
                "pricing and contract preferences in this segment."
            ),
            "monitoring_kpi": "Segment-level churn rate"
        })

    if not recommendations:
        recommendations.append({
            "priority": "Review",
            "area": "Data and monitoring",
            "finding": "No configured churn warning threshold was triggered.",
            "action": (
                "Continue monitoring churn and validate the thresholds "
                "against business objectives."
            ),
            "monitoring_kpi": "Monthly customer churn rate"
        })

    return recommendations
