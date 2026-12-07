def generate_marketing_recommendations(findings, results=None):
    recommendations = []
    results = results or {}

    def add(priority, area, finding, evidence, action, kpi):
        recommendations.append({
            "priority": priority,
            "area": area,
            "finding": finding,
            "evidence": evidence,
            "recommended_action": action,
            "action": action,
            "monitoring_kpi": kpi
        })

    for item in findings or []:
        add(
            item.get("severity", "Review"),
            item.get("dimension", item.get("rule", "Marketing performance")),
            item.get("finding", item.get("rule", "Performance issue detected")),
            item.get("evidence", "Review the available campaign evidence."),
            "Review the affected campaign, audience targeting, messaging and conversion journey before changing budget allocation.",
            "Conversion rate, advertising spend and cost per conversion"
        )

    # Campaign type comparison
    campaign_types = results.get("campaign_type_analysis")
    if campaign_types is not None and not campaign_types.empty:
        data = campaign_types.dropna(subset=["Conversion_Rate_Pct"])
        if len(data) >= 2:
            best = data.loc[data["Conversion_Rate_Pct"].idxmax()]
            worst = data.loc[data["Conversion_Rate_Pct"].idxmin()]
            gap = float(best["Conversion_Rate_Pct"] - worst["Conversion_Rate_Pct"])

            if gap >= 3:
                add(
                    "Medium",
                    "Campaign effectiveness",
                    "Conversion performance differs across campaign types",
                    f"{best['CampaignType']} leads at {best['Conversion_Rate_Pct']:.2f}%, while {worst['CampaignType']} records {worst['Conversion_Rate_Pct']:.2f}%. Gap: {gap:.2f} percentage points.",
                    "Compare campaign objectives, audience quality, messaging and customer journey. Test improvements in weaker campaign types before reallocating budget.",
                    "Campaign conversion rate and cost per conversion"
                )

    # Channel comparison
    channels = results.get("channel_analysis")
    if channels is not None and not channels.empty:
        data = channels.dropna(subset=["Conversion_Rate_Pct"])
        if len(data) >= 2:
            best = data.loc[data["Conversion_Rate_Pct"].idxmax()]
            worst = data.loc[data["Conversion_Rate_Pct"].idxmin()]
            gap = float(best["Conversion_Rate_Pct"] - worst["Conversion_Rate_Pct"])

            add(
                "Review" if gap < 3 else "Medium",
                "Channel performance",
                "Marketing channels show different conversion rates",
                f"{best['CampaignChannel']} leads at {best['Conversion_Rate_Pct']:.2f}%, compared with {worst['CampaignChannel']} at {worst['Conversion_Rate_Pct']:.2f}%. Gap: {gap:.2f} percentage points.",
                "Compare channel audience quality, campaign objectives and cost per conversion. Run controlled tests before shifting advertising budgets.",
                "Channel conversion rate, advertising spend and cost per conversion"
            )

    # Platform data quality
    platforms = results.get("platform_analysis")
    if platforms is not None and len(platforms) <= 1:
        add(
            "Review",
            "Platform data quality",
            "Platform performance cannot currently be compared",
            f"Only {len(platforms)} distinct platform group is available.",
            "Check the AdvertisingPlatform source column and record actual platform names consistently.",
            "Number of distinct platforms and platform-level conversion rate"
        )

    # Advertising tool data quality
    tools = results.get("advertising_tool_analysis")
    if tools is not None and len(tools) <= 1:
        add(
            "Review",
            "Advertising tool data quality",
            "Advertising tool performance cannot currently be compared",
            f"Only {len(tools)} distinct advertising tool group is available.",
            "Validate the AdvertisingTool source column and capture actual tool names consistently.",
            "Number of distinct advertising tools and tool-level cost per conversion"
        )

    if not recommendations:
        overview = results.get("overview", {})
        add(
            "Review",
            "Marketing performance monitoring",
            "No configured marketing warning was triggered",
            f"Overall conversion rate: {overview.get('conversion_rate_pct', 'Not available')}%. Total advertising spend: {overview.get('total_ad_spend', 'Not available')}.",
            "Continue monitoring campaign performance and validate conversion definitions and tracking quality before making budget decisions.",
            "Conversion rate, cost per conversion and return on ad spend"
        )

    return recommendations
