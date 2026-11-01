import pandas as pd
import numpy as np


# ============================================================
# 1. LOAD DATA
# ============================================================


def load_data(file):
    """
    Load a CSV or Excel file into a Pandas DataFrame.
    Supports multiple CSV encodings.
    """

    if file.name.lower().endswith(".csv"):

        encodings = ["utf-8", "cp1252", "latin1"]

        for encoding in encodings:
            try:
                file.seek(0)
                df = pd.read_csv(file, encoding=encoding)
                break

            except UnicodeDecodeError:
                continue

        else:
            raise ValueError(
                "Unable to read CSV file. Please check its encoding."
            )

    elif file.name.lower().endswith((".xlsx", ".xls")):
        df = pd.read_excel(file)

    else:
        raise ValueError("Please upload a CSV or Excel file.")

    return df


# ============================================================
# 2. DATA VALIDATION
# ============================================================

def validate_data(df):
    """
    Check basic data quality.
    """

    validation = {}

    validation["rows"] = df.shape[0]
    validation["columns"] = df.shape[1]

    validation["missing_values"] = int(df.isnull().sum().sum())

    validation["duplicate_rows"] = int(df.duplicated().sum())

    validation["columns"] = list(df.columns)

    return validation


# ============================================================
# 3. BUSINESS KPI ANALYSIS
# ============================================================

def calculate_kpis(df):
    """
    Calculate basic business KPIs for the Sales scenario.
    """

    kpis = {}

    if "Sales" in df.columns:
        kpis["Total Sales"] = float(df["Sales"].sum())

        kpis["Average Sales"] = float(df["Sales"].mean())

    if "Profit" in df.columns:
        kpis["Total Profit"] = float(df["Profit"].sum())

    if "Quantity" in df.columns:
        kpis["Total Quantity"] = float(df["Quantity"].sum())

    # Profit margin
    if "Sales" in df.columns and "Profit" in df.columns:

        total_sales = df["Sales"].sum()

        if total_sales != 0:
            kpis["Profit Margin (%)"] = (
                df["Profit"].sum() / total_sales
            ) * 100

    return kpis


# ============================================================
# 4. SALES BY REGION
# ============================================================

def analyze_region(df):

    if "Region" not in df.columns or "Sales" not in df.columns:
        return pd.DataFrame()

    result = (
        df.groupby("Region")
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum") if "Profit" in df.columns else ("Sales", "sum")
        )
        .reset_index()
        .sort_values("Sales", ascending=False)
    )

    return result


# ============================================================
# 5. SALES BY CATEGORY
# ============================================================

def analyze_category(df):

    if "Category" not in df.columns or "Sales" not in df.columns:
        return pd.DataFrame()

    result = (
        df.groupby("Category")
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum") if "Profit" in df.columns else ("Sales", "sum")
        )
        .reset_index()
        .sort_values("Sales", ascending=False)
    )

    return result


# ============================================================
# 6. SALES BY DISCOUNT
# ============================================================

def analyze_discount(df):

    required_columns = ["Discount", "Sales"]

    if not all(column in df.columns for column in required_columns):
        return pd.DataFrame()

    aggregation = {
        "Sales": ("Sales", "sum")
    }

    if "Profit" in df.columns:
        aggregation["Profit"] = ("Profit", "sum")

    if "Quantity" in df.columns:
        aggregation["Quantity"] = ("Quantity", "sum")

    result = (
        df.groupby("Discount")
        .agg(**aggregation)
        .reset_index()
        .sort_values("Discount")
    )

    return result


# ============================================================
# 7. SALES BY PRODUCT
# ============================================================

def analyze_product(df):

    if "Product Name" not in df.columns or "Sales" not in df.columns:
        return pd.DataFrame()

    aggregation = {
        "Sales": ("Sales", "sum")
    }

    if "Profit" in df.columns:
        aggregation["Profit"] = ("Profit", "sum")

    result = (
        df.groupby("Product Name")
        .agg(**aggregation)
        .reset_index()
        .sort_values("Sales", ascending=False)
    )

    return result


# ============================================================
# 8. CORRELATION ANALYSIS
# ============================================================

def calculate_correlations(df):

    numerical_columns = [
        "Sales",
        "Quantity",
        "Discount",
        "Profit"
    ]

    available_columns = [
        column for column in numerical_columns
        if column in df.columns
    ]

    if len(available_columns) < 2:
        return pd.DataFrame()

    return df[available_columns].corr()


# ============================================================
# 9. ROOT CAUSE / CONTRIBUTING FACTOR SUMMARY
# ============================================================

def identify_contributing_factors(df):

    findings = []

    # --------------------------------------------------------
    # Region analysis
    # --------------------------------------------------------

    if "Region" in df.columns and "Sales" in df.columns:

        region_sales = (
            df.groupby("Region")["Sales"]
            .sum()
            .sort_values(ascending=True)
        )

        lowest_region = region_sales.index[0]
        lowest_region_sales = region_sales.iloc[0]

        highest_region = region_sales.index[-1]
        highest_region_sales = region_sales.iloc[-1]

        findings.append({
            "Factor": "Region",
            "Finding": (
                f"{lowest_region} has the lowest total sales "
                f"among the available regions."
            ),
            "Evidence": (
                f"{lowest_region}: {lowest_region_sales:,.2f} "
                f"vs {highest_region}: {highest_region_sales:,.2f}"
            )
        })

    # --------------------------------------------------------
    # Category analysis
    # --------------------------------------------------------

    if "Category" in df.columns and "Sales" in df.columns:

        category_sales = (
            df.groupby("Category")["Sales"]
            .sum()
            .sort_values(ascending=True)
        )

        lowest_category = category_sales.index[0]
        lowest_category_sales = category_sales.iloc[0]

        findings.append({
            "Factor": "Category",
            "Finding": (
                f"{lowest_category} has the lowest total sales "
                f"among the available categories."
            ),
            "Evidence": (
                f"Sales: {lowest_category_sales:,.2f}"
            )
        })

    # --------------------------------------------------------
    # Discount analysis
    # --------------------------------------------------------

    if "Discount" in df.columns and "Profit" in df.columns:

        discount_profit = (
            df.groupby("Discount")["Profit"]
            .mean()
            .sort_values()
        )

        lowest_discount_level = discount_profit.index[0]
        lowest_profit = discount_profit.iloc[0]

        findings.append({
            "Factor": "Discount",
            "Finding": (
                "Some discount levels are associated with "
                "lower average profit."
            ),
            "Evidence": (
                f"Lowest average profit occurs at discount "
                f"{lowest_discount_level}: {lowest_profit:,.2f}"
            )
        })

    return findings