def generate_sales_recommendations(results: dict) -> list:
    """Generate evidence-linked management actions from Sales analysis."""

    recommendations = []
    diagnostics = results.get("diagnostics", [])

    def add(priority, area, finding, evidence, action, monitoring_kpi):
        recommendations.append({
            "priority": priority,
            "area": area,
            "finding": finding,
            "evidence": evidence,
            "action": action,
            "recommended_action": action,
            "monitoring_kpi": monitoring_kpi
        })

    # 1. Diagnostic-based recommendations
    for finding in diagnostics:
        rule_id = finding.get("rule_id")
        severity = finding.get("severity", "Medium")

        if rule_id == "R01":
            add(
                severity, "Revenue performance",
                "Monthly revenue decline detected.",
                finding.get("evidence", ""),
                "Investigate order volume, customer demand, product mix and regional sales.",
                "Monthly revenue growth rate"
            )

        elif rule_id == "R02":
            add(
                severity, "Profitability",
                "Sales increased while profit declined.",
                finding.get("evidence", ""),
                "Review discounting, product mix, operating costs and margins.",
                "Profit margin and total profit"
            )

        elif rule_id == "R03":
            add(
                severity, "Overall profitability",
                "Overall business profit is negative.",
                finding.get("evidence", ""),
                "Review pricing, costs, discounts and loss-making products.",
                "Total profit and profit margin"
            )

        elif rule_id == "R04":
            add(
                severity, "Profitability",
                "Overall profit margin is below the configured threshold.",
                finding.get("evidence", ""),
                "Investigate low-margin products, categories and discount practices.",
                "Overall profit margin"
            )

        elif rule_id == "R05":
            add(
                severity, "Regional performance",
                "Sales are concentrated in selected regions.",
                finding.get("evidence", ""),
                "Monitor regional dependence and evaluate opportunities in weaker regions.",
                "Regional sales contribution"
            )

    # 2. Loss-making products
    loss_products = results.get("loss_making_products")

    if loss_products is not None and not loss_products.empty:
        count = len(loss_products)

        add(
            "High",
            "Product profitability",
            f"{count} loss-making products were identified.",
            f"Product profitability analysis contains {count} loss-making product records.",
            "Review product pricing, supplier costs, discount exposure and fulfilment costs before deciding on repricing or discontinuation.",
            "Number of loss-making products and product-level profit"
        )

    # 3. Low-margin categories
    categories = results.get("category_profitability")

    if categories is not None and not categories.empty:
        if "Profit Margin (%)" in categories.columns:
            low_margin = categories[
                categories["Profit Margin (%)"] < 5
            ]

            for _, row in low_margin.iterrows():
                add(
                    "High",
                    "Category profitability",
                    f"{row['Category']} has a low profit margin of {row['Profit Margin (%)']:.2f}%.",
                    f"Category profit margin: {row['Profit Margin (%)']:.2f}%.",
                    "Review pricing, product mix, discounting and cost allocation within this category.",
                    f"{row['Category']} category profit margin"
                )

    # 4. Group loss-making discount bands
    discount_data = results.get("discount_impact")

    if discount_data is not None and not discount_data.empty:
        loss_bands = discount_data[
            (discount_data["Discount"] >= 0.30) &
            (discount_data["Profit"] < 0)
        ]

        if not loss_bands.empty:
            bands = ", ".join(
                f"{value:.0%}"
                for value in sorted(loss_bands["Discount"].unique())
            )

            add(
                "High",
                "Discount management",
                f"Negative profit was recorded at discount levels of {bands}.",
                f"{len(loss_bands)} discount levels show negative profit.",
                "Review discount approval controls, transaction margins and product-level economics before changing discount policies.",
                "Profit margin by discount level"
            )

    # 5. Fallback recommendation
    if not recommendations:
        add(
            "Review",
            "Overall performance",
            "No major rule-based issue was identified.",
            "The configured diagnostic rules did not identify a major issue.",
            "Continue monitoring business performance and investigate emerging deviations.",
            "Sales, profit and profit margin"
        )

    return recommendations
