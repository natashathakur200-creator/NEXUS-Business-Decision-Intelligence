import pandas as pd


def analyze_marketing_overview(df):
    required = ["CustomerID", "AdSpend", "Conversion"]
    missing = [c for c in required if c not in df.columns]

    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    data = df.copy()
    data["AdSpend"] = pd.to_numeric(data["AdSpend"], errors="coerce")
    data["Conversion"] = pd.to_numeric(data["Conversion"], errors="coerce")
    data = data.dropna(subset=["AdSpend", "Conversion"])

    total = len(data)
    conversions = int(data["Conversion"].sum())

    return {
        "total_records": total,
        "unique_customers": int(data["CustomerID"].nunique()),
        "total_ad_spend": round(float(data["AdSpend"].sum()), 2),
        "total_conversions": conversions,
        "conversion_rate_pct": round(
            data["Conversion"].mean() * 100, 2
        ) if total else None
    }


def analyze_marketing_by_dimension(df, dimension):
    required = [dimension, "AdSpend", "Conversion"]
    if any(c not in df.columns for c in required):
        return pd.DataFrame()

    data = df[required].copy()
    data["AdSpend"] = pd.to_numeric(data["AdSpend"], errors="coerce")
    data["Conversion"] = pd.to_numeric(
        data["Conversion"], errors="coerce"
    )
    data = data.dropna(subset=["AdSpend", "Conversion"])

    result = data.groupby(dimension, dropna=False).agg(
        Records=("Conversion", "count"),
        Ad_Spend=("AdSpend", "sum"),
        Conversions=("Conversion", "sum"),
        Conversion_Rate=("Conversion", "mean")
    ).reset_index()

    result["Conversion_Rate_Pct"] = (
        result["Conversion_Rate"] * 100
    ).round(2)

    result["Cost_Per_Conversion"] = (
        result["Ad_Spend"] / result["Conversions"].replace(0, pd.NA)
    ).round(2)

    return result.drop(columns=["Conversion_Rate"]).sort_values(
        "Conversion_Rate_Pct", ascending=False
    )


def analyze_campaign_channel(df):
    return analyze_marketing_by_dimension(df, "CampaignChannel")


def analyze_campaign_type(df):
    return analyze_marketing_by_dimension(df, "CampaignType")


def analyze_advertising_platform(df):
    return analyze_marketing_by_dimension(df, "AdvertisingPlatform")


def analyze_advertising_tool(df):
    return analyze_marketing_by_dimension(df, "AdvertisingTool")


def analyze_customer_engagement(df):
    engagement_columns = [
        "WebsiteVisits",
        "PagesPerVisit",
        "TimeOnSite",
        "SocialShares",
        "EmailOpens",
        "EmailClicks"
    ]

    available = [c for c in engagement_columns if c in df.columns]

    if not available:
        return pd.DataFrame()

    data = df[available].copy()

    for column in available:
        data[column] = pd.to_numeric(data[column], errors="coerce")

    return data.describe().round(2).T


def run_marketing_analysis(df):
    return {
        "scenario": "Marketing Performance Analysis",
        "overview": analyze_marketing_overview(df),
        "channel_analysis": analyze_campaign_channel(df),
        "campaign_type_analysis": analyze_campaign_type(df),
        "platform_analysis": analyze_advertising_platform(df),
        "advertising_tool_analysis": analyze_advertising_tool(df),
        "customer_engagement": analyze_customer_engagement(df)
    }
