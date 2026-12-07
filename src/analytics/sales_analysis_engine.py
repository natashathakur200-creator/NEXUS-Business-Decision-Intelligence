
from src.analytics.sales_kpi_engine import calculate_sales_kpis

from src.analytics.sales_performance_engine import (
    analyze_sales_by_region,
    analyze_sales_by_category,
    analyze_sales_by_product,
    analyze_sales_by_segment,
    analyze_discount_performance
)

from src.analytics.sales_trend_engine import analyze_sales_trends
from src.diagnostics.sales_diagnostic_engine import run_sales_diagnostics

from src.diagnostics.sales_contribution_engine import (
    analyze_regional_contribution,
    analyze_category_contribution,
    analyze_product_contribution
)

from src.diagnostics.sales_profitability_engine import (
    analyze_product_profitability,
    analyze_category_profitability,
    identify_loss_making_products
)

from src.diagnostics.discount_analysis_engine import analyze_discount_impact
from src.diagnostics.sales_anomaly_engine import detect_sales_anomalies

from src.analytics.customer_analysis_engine import (
    analyze_customer_performance,
    calculate_customer_metrics
)

from src.analytics.market_basket_engine import analyze_market_basket

from src.recommendations.sales_recommendation_engine import (
    generate_sales_recommendations
)


def run_sales_analysis(df):
    """
    Central coordinator for the NEXUS Sales scenario.
    Combines analytics, diagnostics and management recommendations.
    """

    results = {
        "scenario": "Sales / Revenue Decline",
        "kpis": calculate_sales_kpis(df),
        "regional_performance": analyze_sales_by_region(df),
        "category_performance": analyze_sales_by_category(df),
        "product_performance": analyze_sales_by_product(df),
        "segment_performance": analyze_sales_by_segment(df),
        "discount_performance": analyze_discount_performance(df),
        "monthly_trends": analyze_sales_trends(df),
        "diagnostics": run_sales_diagnostics(df),
        "regional_contribution": analyze_regional_contribution(df),
        "category_contribution": analyze_category_contribution(df),
        "product_contribution": analyze_product_contribution(df),
        "product_profitability": analyze_product_profitability(df),
        "category_profitability": analyze_category_profitability(df),
        "loss_making_products": identify_loss_making_products(df),
        "discount_impact": analyze_discount_impact(df),
        "anomalies": detect_sales_anomalies(df),
        "customer_performance": analyze_customer_performance(df),
        "customer_metrics": calculate_customer_metrics(df),
        "market_basket": analyze_market_basket(df)
    }

    # Generate evidence-linked management recommendations
    results["management_recommendations"] = (
        generate_sales_recommendations(results)
    )

    return results
