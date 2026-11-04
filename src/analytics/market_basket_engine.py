
from collections import Counter
from itertools import combinations

import pandas as pd


def analyze_market_basket(
    df,
    min_support=0.01,
    min_pair_count=2
):
    """
    Identify products frequently purchased together.

    Required fields:
    - Order ID
    - Product Name

    Uses transaction-level product combinations.
    """

    required = ["Order ID", "Product Name"]
    missing = [c for c in required if c not in df.columns]

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    data = df[required].dropna().copy()

    if data.empty:
        return pd.DataFrame()

    # Count each product only once per order
    transactions = (
        data.groupby("Order ID")["Product Name"]
        .apply(lambda products: sorted(set(products)))
    )

    total_orders = len(transactions)

    if total_orders == 0:
        return pd.DataFrame()

    product_counts = Counter()
    pair_counts = Counter()

    for products in transactions:
        product_counts.update(products)
        pair_counts.update(combinations(products, 2))

    results = []

    for (product_a, product_b), count in pair_counts.items():

        support = count / total_orders

        if support < min_support or count < min_pair_count:
            continue

        confidence_a_to_b = count / product_counts[product_a]
        confidence_b_to_a = count / product_counts[product_b]

        support_a = product_counts[product_a] / total_orders
        support_b = product_counts[product_b] / total_orders

        lift = support / (support_a * support_b)

        results.append({
            "Product A": product_a,
            "Product B": product_b,
            "Pair Count": count,
            "Support (%)": support * 100,
            "Confidence A to B (%)": confidence_a_to_b * 100,
            "Confidence B to A (%)": confidence_b_to_a * 100,
            "Lift": lift
        })

    if not results:
        return pd.DataFrame()

    return (
        pd.DataFrame(results)
        .sort_values(
            ["Lift", "Pair Count"],
            ascending=[False, False]
        )
        .reset_index(drop=True)
    )
