from datetime import datetime


def build_executive_report(results):
    diagnostics = results.get("diagnostics", [])

    # Support both recommendation keys.
    recommendations = results.get(
        "management_recommendations",
        results.get("recommendations", [])
    )

    return {
        "project": "NEXUS – Business Decision Intelligence",
        "scenario": results.get("scenario", "Not specified"),
        "generated_at": datetime.now().isoformat(timespec="seconds"),

        "executive_summary": {
            "scenario": results.get("scenario"),
            "key_metrics": results.get("kpis", results.get("overview", {})),
            "diagnostic_count": len(diagnostics),
            "recommendation_count": len(recommendations)
        },

        "analytical_results": {
            key: value
            for key, value in results.items()
            if key not in [
                "scenario",
                "diagnostics",
                "recommendations",
                "management_recommendations"
            ]
        },

        "diagnostic_findings": diagnostics,
        "management_recommendations": recommendations,

        "governance": {
            "decision_status": "Requires human review",
            "limitations": [
                "Observed relationships do not establish causation.",
                "Recommendations require business-context validation.",
                "Predictions are estimates and may contain uncertainty.",
                "Final management decisions remain with human users."
            ]
        }
    }
