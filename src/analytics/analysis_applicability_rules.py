ANALYSIS_REQUIREMENTS = {
    "trend_analysis": {
        "required": ["date"],
        "description": "Requires a usable date or time field."
    },
    "forecasting": {
        "required": ["date", "numeric_metric"],
        "description": "Requires historical dates and a numeric business metric."
    },
    "customer_segmentation": {
        "required": ["customer_id"],
        "description": "Requires a customer identifier."
    },
    "market_basket": {
        "required": ["transaction_id", "product"],
        "description": "Requires transaction and product identifiers."
    },
    "profitability": {
        "required": ["sales", "profit"],
        "description": "Requires sales and profit measures."
    },
    "churn_analysis": {
        "required": ["customer_id", "churn"],
        "description": "Requires customer identifiers and a churn outcome."
    },
    "conversion_analysis": {
        "required": ["conversion"],
        "description": "Requires a conversion outcome field."
    }
}


def assess_analysis_requirements(available_fields):
    fields = {str(field).strip().lower() for field in available_fields}
    results = []

    aliases = {
        "date": ["order date", "date received", "date", "transaction date"],
        "numeric_metric": ["sales", "revenue", "profit", "adspend"],
        "customer_id": ["customerid", "customer id", "customer_id"],
        "transaction_id": ["order id", "transaction id", "transaction_id"],
        "product": ["product name", "product", "item"],
        "sales": ["sales", "revenue"],
        "profit": ["profit"],
        "churn": ["churn"],
        "conversion": ["conversion"]
    }

    for analysis, specification in ANALYSIS_REQUIREMENTS.items():
        missing = []

        for requirement in specification["required"]:
            possible_fields = aliases.get(requirement, [requirement])
            if not any(field.lower() in fields for field in possible_fields):
                missing.append(requirement)

        results.append({
            "analysis": analysis,
            "status": "Applicable" if not missing else "Not applicable",
            "missing_requirements": missing,
            "description": specification["description"]
        })

    return results
