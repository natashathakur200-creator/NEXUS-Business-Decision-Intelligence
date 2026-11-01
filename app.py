import streamlit as st
import pandas as pd

from src.analysis import (
    load_data,
    validate_data,
    calculate_kpis,
    analyze_region,
    analyze_category,
    analyze_discount,
    analyze_product,
    calculate_correlations,
    identify_contributing_factors
)


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Nexus | Business Decision Intelligence",
    page_icon="N",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ============================================================
# ENTERPRISE DESIGN SYSTEM
# ============================================================

st.markdown(
    """
    <style>

    /* ======================================================
       GLOBAL
       ====================================================== */

    .stApp {
        background: #F7F8FA;
        color: #172033;
    }

    .block-container {
        max-width: 1280px;
        padding-top: 1.5rem;
        padding-bottom: 4rem;
    }

    * {
        font-family:
            -apple-system,
            BlinkMacSystemFont,
            "Segoe UI",
            Roboto,
            Helvetica,
            Arial,
            sans-serif;
    }


    /* ======================================================
       HIDE STREAMLIT CHROME
       ====================================================== */

    #MainMenu {
        visibility: hidden;
    }

    footer {
        visibility: hidden;
    }

    header[data-testid="stHeader"] {
        background: transparent;
    }


    /* ======================================================
       TOP BRAND BAR
       ====================================================== */

    .brand-mark {
        font-size: 14px;
        font-weight: 700;
        letter-spacing: 0.08em;
        color: #173B6C;
        text-transform: uppercase;
    }

    .brand-line {
        height: 1px;
        background: #E5E7EB;
        margin-top: 14px;
        margin-bottom: 45px;
    }


    /* ======================================================
       HERO
       ====================================================== */

    .hero-kicker {
        color: #3568A8;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 0.12em;
        text-transform: uppercase;
        margin-bottom: 12px;
    }

    .hero-title {
        font-size: 46px;
        line-height: 1.08;
        letter-spacing: -0.035em;
        font-weight: 700;
        color: #111827;
        margin-bottom: 18px;
    }

    .hero-description {
        max-width: 780px;
        color: #667085;
        font-size: 17px;
        line-height: 1.65;
        margin-bottom: 0;
    }


    /* ======================================================
       SECTION LABELS
       ====================================================== */

    .section-label {
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 0.1em;
        text-transform: uppercase;
        color: #3568A8;
        margin-bottom: 8px;
    }

    .section-heading {
        font-size: 26px;
        font-weight: 650;
        letter-spacing: -0.02em;
        color: #172033;
        margin-bottom: 7px;
    }

    .section-description {
        color: #667085;
        font-size: 14px;
        margin-bottom: 22px;
    }


    /* ======================================================
       INPUT CONTAINERS
       ====================================================== */

    div[data-testid="stVerticalBlockBorderWrapper"] {
        border-radius: 16px;
        border: 1px solid #E4E7EC;
        background: #FFFFFF;
        box-shadow: 0 8px 30px rgba(16, 24, 40, 0.035);
    }


    /* ======================================================
       SELECTBOX
       ====================================================== */

    div[data-baseweb="select"] > div {
        border-radius: 10px;
        border: 1px solid #D0D5DD;
        min-height: 52px;
        background: #FFFFFF;
    }

    div[data-baseweb="select"] > div:hover {
        border-color: #3568A8;
    }


    /* ======================================================
       FILE UPLOADER
       ====================================================== */

    section[data-testid="stFileUploaderDropzone"] {
        border: 1.5px dashed #B8C4D4;
        border-radius: 12px;
        background: #F9FAFB;
        min-height: 190px;
    }

    section[data-testid="stFileUploaderDropzone"]:hover {
        border-color: #3568A8;
        background: #F5F8FC;
    }


    /* ======================================================
       PRIMARY BUTTON
       ====================================================== */

    div.stButton > button {
        width: 100%;
        min-height: 52px;
        border-radius: 10px;
        border: none;
        background: #173B6C;
        color: #FFFFFF;
        font-size: 15px;
        font-weight: 650;
        letter-spacing: 0.01em;
        transition: all 0.2s ease;
    }

    div.stButton > button:hover {
        background: #0F2E57;
        border: none;
        color: #FFFFFF;
        transform: translateY(-1px);
        box-shadow: 0 8px 20px rgba(23, 59, 108, 0.18);
    }


    /* ======================================================
       SECONDARY BUTTON
       ====================================================== */

    div.stDownloadButton > button {
        border-radius: 9px;
        min-height: 44px;
    }


    /* ======================================================
       METRICS
       ====================================================== */

    div[data-testid="stMetric"] {
        background: #FFFFFF;
        border: 1px solid #E4E7EC;
        border-radius: 14px;
        padding: 20px 22px;
        box-shadow: 0 4px 18px rgba(16, 24, 40, 0.025);
    }

    div[data-testid="stMetricLabel"] {
        color: #667085;
        font-size: 12px;
        font-weight: 600;
    }

    div[data-testid="stMetricValue"] {
        color: #172033;
        font-size: 27px;
        font-weight: 700;
    }


    /* ======================================================
       TABS
       ====================================================== */

    button[data-baseweb="tab"] {
        font-size: 14px;
        font-weight: 600;
        color: #667085;
    }

    button[data-baseweb="tab"][aria-selected="true"] {
        color: #173B6C;
    }


    /* ======================================================
       DATAFRAMES
       ====================================================== */

    div[data-testid="stDataFrame"] {
        border: 1px solid #E4E7EC;
        border-radius: 12px;
        overflow: hidden;
    }


    /* ======================================================
       ALERTS
       ====================================================== */

    div[data-testid="stAlert"] {
        border-radius: 10px;
    }


    /* ======================================================
       EXECUTIVE INSIGHT
       ====================================================== */

    .insight-number {
        color: #3568A8;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 0.08em;
    }


    /* ======================================================
       FOOTER
       ====================================================== */

    .enterprise-footer {
        text-align: center;
        color: #98A2B3;
        font-size: 12px;
        padding-top: 28px;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ============================================================
# BRAND
# ============================================================

st.markdown(
    '<div class="brand-mark">NEXUS · BUSINESS DECISION INTELLIGENCE</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="brand-line"></div>',
    unsafe_allow_html=True
)


# ============================================================
# HERO
# ============================================================

st.markdown(
    '<div class="hero-kicker">Decision Intelligence Platform</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="hero-title">'
    'Understand what changed.<br>'
    'Know where to act.'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="hero-description">'
    'Nexus analyses business data to identify meaningful patterns, '
    'surface likely contributing factors, and translate evidence '
    'into decision-ready insights.'
    '</div>',
    unsafe_allow_html=True
)

st.write("")


# ============================================================
# WORKSPACE — PROBLEM + DATA
# ============================================================

st.markdown(
    '<div class="section-label">Analysis Workspace</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-heading">Define the business question</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-description">'
    'Start by identifying the business issue you want to investigate '
    'and provide the dataset that contains the relevant evidence.'
    '</div>',
    unsafe_allow_html=True
)


# ============================================================
# INPUT AREA
# ============================================================

left, right = st.columns(
    [1, 1],
    gap="large"
)


# ============================================================
# BUSINESS PROBLEM
# ============================================================

with left:

    with st.container(border=True):

        st.markdown(
            '<div class="section-label">01 · Business Problem</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            "### What are you investigating?"
        )

        st.caption(
            "Select the business problem that best represents "
            "the situation you are trying to understand."
        )

        business_problem = st.selectbox(
            "Business problem",
            [
                "Sales / Revenue Decline",
                "Customer Churn",
                "Increase in Customer Complaints",
                "Marketing Campaign Performance Decline"
            ],
            label_visibility="collapsed"
        )

        st.write("")

        if business_problem == "Sales / Revenue Decline":

            st.caption(
                "Analyse sales performance, regional variation, "
                "product/category performance, discounts and profit."
            )

        elif business_problem == "Customer Churn":

            st.caption(
                "Analyse customer characteristics and service "
                "patterns associated with customer churn."
            )

        elif business_problem == "Increase in Customer Complaints":

            st.caption(
                "Analyse complaint patterns across products, "
                "companies, locations and response performance."
            )

        else:

            st.caption(
                "Analyse campaign performance using spend, CTR, "
                "conversion and channel-level patterns."
            )


# ============================================================
# DATA UPLOAD
# ============================================================

with right:

    with st.container(border=True):

        st.markdown(
            '<div class="section-label">02 · Business Data</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            "### Provide the evidence"
        )

        st.caption(
            "Upload the CSV or Excel dataset relevant to the "
            "business problem selected above."
        )

        uploaded_file = st.file_uploader(
            "Upload dataset",
            type=["csv", "xlsx", "xls"],
            label_visibility="collapsed"
        )

        if uploaded_file is None:

            st.caption(
                "Supported formats: CSV, XLSX, XLS"
            )

        else:

            st.success(
                f"Dataset ready · {uploaded_file.name}"
            )


# ============================================================
# START ANALYSIS
# ============================================================

st.write("")

button_col_left, button_col, button_col_right = st.columns(
    [1, 2, 1]
)

with button_col:

    start_analysis = st.button(
        "Start Business Analysis  →",
        type="primary",
        use_container_width=True
    )


# ============================================================
# VALIDATION BEFORE ANALYSIS
# ============================================================

if start_analysis and uploaded_file is None:

    st.error(
        "Please select a business problem and upload a dataset "
        "before starting the analysis."
    )


# ============================================================
# ANALYSIS ENGINE
# ============================================================

if start_analysis and uploaded_file is not None:

    st.divider()

    # --------------------------------------------------------
    # LOAD DATA
    # --------------------------------------------------------

    try:

        with st.spinner(
            "Preparing your business analysis..."
        ):

            df = load_data(uploaded_file)

            validation = validate_data(df)

        st.success(
            "Analysis workspace prepared successfully."
        )


        # ====================================================
        # ANALYSIS HEADER
        # ====================================================

        st.markdown(
            '<div class="section-label">Analysis Results</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="section-heading">'
            f'{business_problem}'
            '</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            '<div class="section-description">'
            'The following analysis summarises the available evidence '
            'and highlights patterns that may warrant management attention.'
            '</div>',
            unsafe_allow_html=True
        )


        # ====================================================
        # DATA HEALTH
        # ====================================================

        st.markdown(
            "### Data Health"
        )

        total_rows = validation["rows"]

        total_columns = len(
            validation["columns"]
        )

        missing_values = validation[
            "missing_values"
        ]

        duplicate_rows = validation[
            "duplicate_rows"
        ]


        metric_1, metric_2, metric_3, metric_4 = st.columns(4)


        with metric_1:

            st.metric(
                "Records",
                f"{total_rows:,}"
            )


        with metric_2:

            st.metric(
                "Variables",
                f"{total_columns:,}"
            )


        with metric_3:

            st.metric(
                "Missing Values",
                f"{missing_values:,}"
            )


        with metric_4:

            st.metric(
                "Duplicate Rows",
                f"{duplicate_rows:,}"
            )


        if missing_values > 0:

            st.warning(
                f"{missing_values:,} missing values were detected. "
                "Interpret findings with appropriate caution."
            )

        else:

            st.success(
                "Data quality check passed · No missing values detected."
            )


        # ====================================================
        # SALES SCENARIO
        # ====================================================

        if business_problem == "Sales / Revenue Decline":

            kpis = calculate_kpis(df)


            # ------------------------------------------------
            # EXECUTIVE TABS
            # ------------------------------------------------

            overview_tab, performance_tab, drivers_tab, data_tab = st.tabs(
                [
                    "Executive Overview",
                    "Performance Analysis",
                    "Likely Drivers",
                    "Dataset"
                ]
            )


            # =================================================
            # EXECUTIVE OVERVIEW
            # =================================================

            with overview_tab:

                st.markdown(
                    "### Executive Overview"
                )

                st.caption(
                    "A concise view of the commercial performance "
                    "represented in the uploaded dataset."
                )


                # --------------------------------------------
                # KPIs
                # --------------------------------------------

                if kpis:

                    kpi_items = list(
                        kpis.items()
                    )

                    first_row = kpi_items[:4]

                    columns = st.columns(
                        len(first_row)
                    )

                    for column, (name, value) in zip(
                        columns,
                        first_row
                    ):

                        with column:

                            if "Margin" in name:

                                formatted = (
                                    f"{value:.2f}%"
                                )

                            else:

                                formatted = (
                                    f"{value:,.2f}"
                                )

                            st.metric(
                                name,
                                formatted
                            )


                    if len(kpi_items) > 4:

                        st.write("")

                        remaining = kpi_items[4:]

                        columns = st.columns(
                            len(remaining)
                        )

                        for column, (name, value) in zip(
                            columns,
                            remaining
                        ):

                            with column:

                                if "Margin" in name:

                                    formatted = (
                                        f"{value:.2f}%"
                                    )

                                else:

                                    formatted = (
                                        f"{value:,.2f}"
                                    )

                                st.metric(
                                    name,
                                    formatted
                                )


                st.write("")


                # --------------------------------------------
                # COMMERCIAL SNAPSHOT
                # --------------------------------------------

                st.markdown(
                    "### Commercial Snapshot"
                )


                snapshot_left, snapshot_right = st.columns(
                    2,
                    gap="large"
                )


                # REGION

                with snapshot_left:

                    with st.container(border=True):

                        st.markdown(
                            "#### Regional Performance"
                        )

                        region_data = analyze_region(df)

                        if not region_data.empty:

                            st.bar_chart(
                                region_data.set_index(
                                    "Region"
                                )["Sales"]
                            )

                            st.dataframe(
                                region_data,
                                use_container_width=True,
                                hide_index=True
                            )

                        else:

                            st.info(
                                "Regional analysis is unavailable "
                                "because the required fields were "
                                "not found."
                            )


                # CATEGORY

                with snapshot_right:

                    with st.container(border=True):

                        st.markdown(
                            "#### Category Performance"
                        )

                        category_data = analyze_category(
                            df
                        )

                        if not category_data.empty:

                            st.bar_chart(
                                category_data.set_index(
                                    "Category"
                                )["Sales"]
                            )

                            st.dataframe(
                                category_data,
                                use_container_width=True,
                                hide_index=True
                            )

                        else:

                            st.info(
                                "Category analysis is unavailable "
                                "because the required fields were "
                                "not found."
                            )


                st.write("")

                st.markdown(
                    "### Executive Interpretation"
                )

                st.info(
                    """
                    This analysis identifies observable differences
                    across the available business dimensions.

                    The findings should be interpreted as evidence
                    for management investigation rather than as
                    confirmed causal explanations.
                    """
                )


            # =================================================
            # PERFORMANCE ANALYSIS
            # =================================================

            with performance_tab:

                st.markdown(
                    "### Performance Analysis"
                )

                st.caption(
                    "Explore the dimensions that may be relevant "
                    "to sales performance."
                )


                region_tab, category_tab, product_tab, relationship_tab = st.tabs(
                    [
                        "Region",
                        "Category & Discount",
                        "Products",
                        "Relationships"
                    ]
                )


                # --------------------------------------------
                # REGION
                # --------------------------------------------

                with region_tab:

                    region_data = analyze_region(
                        df
                    )

                    if not region_data.empty:

                        st.markdown(
                            "#### Regional Sales Performance"
                        )

                        st.dataframe(
                            region_data,
                            use_container_width=True,
                            hide_index=True
                        )

                        st.bar_chart(
                            region_data.set_index(
                                "Region"
                            )["Sales"]
                        )

                    else:

                        st.warning(
                            "Region or Sales columns "
                            "were not found."
                        )


                # --------------------------------------------
                # CATEGORY / DISCOUNT
                # --------------------------------------------

                with category_tab:

                    category_data = analyze_category(
                        df
                    )

                    if not category_data.empty:

                        st.markdown(
                            "#### Category Performance"
                        )

                        st.dataframe(
                            category_data,
                            use_container_width=True,
                            hide_index=True
                        )


                    st.write("")


                    discount_data = analyze_discount(
                        df
                    )

                    if not discount_data.empty:

                        st.markdown(
                            "#### Discount Analysis"
                        )

                        st.dataframe(
                            discount_data,
                            use_container_width=True,
                            hide_index=True
                        )

                    else:

                        st.info(
                            "Discount analysis is unavailable "
                            "for this dataset."
                        )


                # --------------------------------------------
                # PRODUCTS
                # --------------------------------------------

                with product_tab:

                    product_data = analyze_product(
                        df
                    )

                    if not product_data.empty:

                        st.markdown(
                            "#### Top Products by Sales"
                        )

                        st.dataframe(
                            product_data.head(20),
                            use_container_width=True,
                            hide_index=True
                        )

                        st.markdown(
                            "#### Highest-Selling Products"
                        )

                        top_products = product_data.head(
                            10
                        )

                        st.bar_chart(
                            top_products.set_index(
                                "Product Name"
                            )["Sales"]
                        )

                    else:

                        st.warning(
                            "Product Name or Sales "
                            "column was not found."
                        )


                # --------------------------------------------
                # RELATIONSHIPS
                # --------------------------------------------

                with relationship_tab:

                    st.markdown(
                        "#### Statistical Relationships"
                    )

                    correlation_data = calculate_correlations(
                        df
                    )

                    if not correlation_data.empty:

                        st.dataframe(
                            correlation_data.round(2),
                            use_container_width=True
                        )

                        st.caption(
                            "Correlation indicates statistical "
                            "association. It does not establish "
                            "causation."
                        )

                    else:

                        st.info(
                            "Not enough numerical variables "
                            "were available."
                        )


            # =================================================
            # LIKELY DRIVERS
            # =================================================

            with drivers_tab:

                st.markdown(
                    "### Likely Contributing Factors"
                )

                st.caption(
                    "Patterns identified from the available "
                    "business data."
                )


                st.warning(
                    """
                    These are observed patterns, not confirmed
                    causal relationships. Management validation is
                    required before making a business decision.
                    """
                )


                findings = identify_contributing_factors(
                    df
                )


                if findings:

                    for index, finding in enumerate(
                        findings,
                        start=1
                    ):

                        with st.container(
                            border=True
                        ):

                            st.caption(
                                f"FACTOR {index}"
                            )

                            st.markdown(
                                f"### {finding['Factor']}"
                            )

                            st.markdown(
                                "**Observed Pattern**"
                            )

                            st.write(
                                finding["Finding"]
                            )

                            st.markdown(
                                "**Supporting Evidence**"
                            )

                            st.write(
                                finding["Evidence"]
                            )


                    st.write("")

                    st.markdown(
                        "### Management Review"
                    )

                    st.info(
                        """
                        Use these findings as investigation priorities.

                        Recommended sequence:

                        **Validate → Investigate → Test → Act → Monitor**
                        """
                    )

                else:

                    st.info(
                        "No contributing factors could be "
                        "identified from the available fields."
                    )


            # =================================================
            # DATASET
            # =================================================

            with data_tab:

                st.markdown(
                    "### Source Dataset"
                )

                st.caption(
                    f"{len(df):,} records · "
                    f"{len(df.columns):,} variables"
                )


                st.dataframe(
                    df.head(100),
                    use_container_width=True,
                    hide_index=True
                )


                csv_data = df.to_csv(
                    index=False
                ).encode(
                    "utf-8"
                )


                st.download_button(
                    "Download Dataset",
                    data=csv_data,
                    file_name="business_dataset.csv",
                    mime="text/csv"
                )


        # ====================================================
        # OTHER SCENARIOS
        # ====================================================

        else:

            st.markdown(
                "### Analysis Module"
            )

            st.info(
                f"""
                **{business_problem}**

                This business scenario is part of the platform
                architecture.

                The analytical module for this scenario will use
                the relevant dataset fields to identify patterns,
                contributing factors and decision opportunities.
                """
            )

            st.markdown(
                "### Platform Architecture"
            )

            architecture_1, architecture_2, architecture_3 = st.columns(
                3
            )

            with architecture_1:

                with st.container(border=True):

                    st.markdown(
                        "#### Data Layer"
                    )

                    st.write(
                        "Validation, cleaning and structured "
                        "business data preparation."
                    )


            with architecture_2:

                with st.container(border=True):

                    st.markdown(
                        "#### Intelligence Layer"
                    )

                    st.write(
                        "KPIs, patterns, anomalies and "
                        "likely contributing factors."
                    )


            with architecture_3:

                with st.container(border=True):

                    st.markdown(
                        "#### Decision Layer"
                    )

                    st.write(
                        "Business explanations, actions and "
                        "human validation."
                    )


    except Exception as error:

        st.error(
            "The analysis could not be completed."
        )

        st.exception(error)


# ============================================================
# FOOTER
# ============================================================

st.write("")

st.divider()

st.markdown(
    '<div class="enterprise-footer">'
    'NEXUS · Business Decision Intelligence'
    ' &nbsp;|&nbsp; '
    'Evidence-led analysis for better business decisions'
    '</div>',
    unsafe_allow_html=True
)