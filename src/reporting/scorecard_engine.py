def build_scenario_scorecard(results):
    scenario = results.get("scenario", "Unknown scenario")
    overview = results.get("overview", results.get("kpis", {}))

    diagnostics = results.get("diagnostics", [])
    recommendations = results.get("recommendations", [])

    return {
        "scenario": scenario,
        "key_metrics": overview,
        "total_diagnostic_findings": len(diagnostics),
        "high_priority_findings": sum(
            1 for item in diagnostics
            if str(item.get("severity", "")).lower() == "high"
        ),
        "medium_priority_findings": sum(
            1 for item in diagnostics
            if str(item.get("severity", "")).lower() == "medium"
        ),
        "total_recommendations": len(recommendations),
        "management_review_required": True
    }
