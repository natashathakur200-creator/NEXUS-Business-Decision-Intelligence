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

        uploaded_file = None
        use_existing_complaints = False

        if business_problem == "Increase in Customer Complaints":

            data_source = st.radio(
                "Choose data source",
                [
                    "Use existing CFPB complaints dataset",
                    "Upload another dataset"
                ],
                key="complaints_data_source"
            )

            use_existing_complaints = (
                data_source == "Use existing CFPB complaints dataset"
            )

            if use_existing_complaints:
                complaints_dataset = st.radio(
                    "Select CFPB dataset",
                    [
                        "Development Sample (100,000 records)",
                        "Full Dataset (18.85 million records)"
                    ],
                    index=0,
                    key="cfpb_dataset_choice"
                )

                st.success(f"Selected: {complaints_dataset}")

                if complaints_dataset.startswith("Development"):
                    st.caption(
                        "NEXUS will use the 100,000-record development sample."
                    )
                else:
                    st.warning(
                        "The full dataset contains approximately 18.85 million records "
                        "and may take considerably longer to process."
                    )
            else:
                uploaded_file = st.file_uploader(
                    "Upload complaints dataset",
                    type=["csv", "xlsx", "xls"],
                    label_visibility="collapsed"
                )

        else:
            uploaded_file = st.file_uploader(
                "Upload dataset",
                type=["csv", "xlsx", "xls"],
                label_visibility="collapsed"
            )

        if uploaded_file is not None:
            st.success(f"Dataset ready: {uploaded_file.name}")
        elif not use_existing_complaints:
            st.caption("Supported formats: CSV, XLSX, XLS")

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

if (
    start_analysis
    and uploaded_file is None
    and not use_existing_complaints
):

    st.error(
        "Please select a data source before starting the analysis."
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

                # NEXUS EXECUTIVE INTELLIGENCE
                from src.nexus_engine import run_nexus_decision_engine

                st.markdown("### NEXUS Executive Intelligence")
                st.caption("Evidence-based business analysis with AI-assisted management interpretation.")

                with st.spinner("NEXUS is preparing the executive report..."):
                    nexus_output = run_nexus_decision_engine(
                        df,
                        "S01",
                        use_ai=True
                    )

                nexus_report = nexus_output["report"]
                executive_summary = nexus_report.get("executive_summary", {})
                key_metrics = executive_summary.get("key_metrics", {})

                metric_columns = st.columns(4)

                metric_display = [
                    ("Total Sales", "Total Sales"),
                    ("Total Profit", "Total Profit"),
                    ("Profit Margin", "Profit Margin (%)"),
                    ("Distinct Orders", "Distinct Orders")
                ]

                for column, (label, metric_key) in zip(metric_columns, metric_display):
                    value = key_metrics.get(metric_key)
                    with column:
                        if value is not None:
                            if metric_key == "Profit Margin (%)":
                                st.metric(label, f"{value:.2f}%")
                            elif metric_key == "Distinct Orders":
                                st.metric(label, f"{value:,.0f}")
                            else:
                                st.metric(label, f"{value:,.2f}")
                        else:
                            st.metric(label, "Not available")

                st.markdown("#### Key Diagnostic Findings")

                findings = nexus_report.get("diagnostic_findings", [])

                if findings:
                    for finding in findings:
                        severity = str(finding.get("severity", "Information"))
                        st.warning(
                            f"**{finding.get('rule_name', 'Finding')} ? {severity}**\n\n"
                            f"{finding.get('interpretation', 'No interpretation available.')}\n\n"
                            f"**Evidence:** {finding.get('evidence', 'Not available.')}"
                        )
                else:
                    st.info("No rule-based diagnostic findings were identified.")

                st.markdown("#### Gemini Management Interpretation")

                if nexus_output.get("ai_insights"):
                    validation = nexus_output.get("ai_validation") or {}
                    if validation.get("valid"):
                        st.success("AI response structure validated.")
                    else:
                        st.warning(
                            "AI response requires additional review. Missing sections: "
                            + ", ".join(validation.get("missing_sections", []))
                        )

                    st.info(
                        "AI-generated decision support only. All findings and actions "
                        "must be reviewed and approved by a human manager."
                    )

                    with st.container(border=True):
                        formatted_ai_response = nexus_output["ai_insights"].replace("$", r"\$")
                        st.markdown(formatted_ai_response)

                    st.caption("Source: Gemini AI | Status: Pending human review")

                elif nexus_output.get("ai_error"):
                    st.warning(nexus_output["ai_error"])
                    st.info("The Python-based business analysis remains available.")
                else:
                    st.info("AI interpretation was not generated.")

                st.markdown("#### Python Rule-Based Management Recommendations")

                recommendations = nexus_report.get("management_recommendations", [])

                if recommendations:
                    for index, recommendation in enumerate(recommendations, start=1):
                        st.write(f"**{index}.** {recommendation}")
                else:
                    st.info(
                        "No rule-based recommendations were generated by the Python "
                        "rules for this analysis."
                    )

                with st.expander("View NEXUS technical evidence"):
                    st.write("**Analysis scenario:**", nexus_report.get("scenario"))
                    st.write("**Diagnostic count:**", executive_summary.get("diagnostic_count", 0))
                    st.write("**Recommendation count:**", executive_summary.get("recommendation_count", 0))
                    st.write("**Approval status:**", nexus_output.get("approval_status"))
                    st.json(nexus_report.get("governance", {}))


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
# LARGE CFPB COMPLAINTS DATASET WORKFLOW
# ============================================================

if start_analysis and use_existing_complaints:

    from pathlib import Path
    from src.nexus_engine import run_nexus_decision_engine_from_file

    data_folder = Path(__file__).resolve().parent / "data"

   if complaints_dataset.startswith("Development"):
    complaints_path = data_folder / "complaints_sample.csv"
else:
    complaints_path = data_folder / "complaints.csv"

    # Use the sample dataset when the full dataset is unavailable
    if not complaints_path.is_file():
        complaints_path = data_folder / "complaints_sample.csv"

    try:
        if not complaints_path.is_file():
            st.error(
                f"Complaints dataset not found: {complaints_path}"
            )
        else:
            st.divider()
            st.markdown("### NEXUS Complaints Analysis")

            with st.spinner(
                f"Processing {complaints_dataset} in chunks..."
            ):
                nexus_output = run_nexus_decision_engine_from_file(
                    complaints_path,
                    "S03",
                    use_ai=False,
                    chunksize=200000
                )

            report = nexus_output["report"]
            summary = report["executive_summary"]["key_metrics"]

            st.success("Complaints analysis completed.")

            metric_1, metric_2, metric_3 = st.columns(3)

            with metric_1:
                st.metric(
                    "Total complaints",
                    f'{summary.get("total_complaints", 0):,}'
                )

            with metric_2:
                st.metric(
                    "Products covered",
                    f'{summary.get("products_covered", 0):,}'
                )

            with metric_3:
                st.metric(
                    "Records with valid dates",
                    f'{summary.get("records_with_valid_dates", 0):,}'
                )

            st.markdown("### Complaint patterns at a glance")

            product_data = report["analytical_results"].get("product_analysis")
            company_data = report["analytical_results"].get("company_analysis")
            state_data = report["analytical_results"].get("state_analysis")
            monthly_data = report["analytical_results"].get("monthly_trends")

            chart_left, chart_right = st.columns(2)

            with chart_left:
                st.markdown("**Products generating the most complaints**")
                if product_data is not None and not product_data.empty:
                    st.bar_chart(
                        product_data.head(10).set_index("Product")["Complaint_Count"],
                        horizontal=True
                    )

            with chart_right:
                st.markdown("**Companies with the highest complaint volumes**")
                if company_data is not None and not company_data.empty:
                    st.bar_chart(
                        company_data.head(10).set_index("Company")["Complaint_Count"],
                        horizontal=True
                    )

            chart_left, chart_right = st.columns(2)

            with chart_left:
                st.markdown("**States with the highest complaint volumes**")
                if state_data is not None and not state_data.empty:
                    st.bar_chart(
                        state_data.head(10).set_index("State")["Complaint_Count"],
                        horizontal=True
                    )

            with chart_right:
                st.markdown("**Monthly complaint volume**")
                if monthly_data is not None and not monthly_data.empty:
                    trend_data = monthly_data.copy()
                    trend_data["Month"] = trend_data["Month"].astype(str)
                    st.line_chart(
                        trend_data.set_index("Month")["Complaint_Count"]
                    )
                    if trend_data["Month"].iloc[-1].endswith("-11"):
                        st.warning(
                            "The latest November period may be incomplete. "
                            "Do not compare it directly with full months."
                        )

            st.markdown("### What needs management attention?")

            findings = report.get("diagnostic_findings", [])
            recommendations = report.get(
                "management_recommendations", []
            )

            if findings:
                for index, finding in enumerate(findings, start=1):
                    with st.container(border=True):
                        if isinstance(finding, dict):
                            st.markdown(
                                f"**{index}. {finding.get('rule', 'Business finding')}**"
                            )
                            st.caption(
                                f"Severity: {finding.get('severity', 'Review')}"
                            )
                            st.write(
                                finding.get(
                                    "evidence",
                                    "Further investigation is recommended."
                                )
                            )
                        else:
                            st.markdown(f"**Finding {index}**")
                            st.write(finding)
            else:
                st.info(
                    "No diagnostic findings were generated "
                    "from the available checks."
                )

            st.markdown("### Suggested management actions")

            if recommendations:
                for index, recommendation in enumerate(
                    recommendations, start=1
                ):
                    with st.container(border=True):
                        if isinstance(recommendation, dict):
                            st.markdown(
                                f"**Action {index}: "
                                f"{recommendation.get('area', 'Management review')}**"
                            )
                            st.caption(
                                f"Priority: {recommendation.get('priority', 'Review')}"
                            )
                            st.write(
                                recommendation.get(
                                    "recommended_action",
                                    "Investigate the finding and validate the appropriate action."
                                )
                            )
                            st.markdown(
                                "**What to monitor**"
                            )
                            st.write(
                                recommendation.get(
                                    "monitoring_kpi",
                                    "Monitor the relevant business performance indicator."
                                )
                            )
                        else:
                            st.markdown(f"**Action {index}**")
                            st.write(recommendation)
            else:
                st.info("No recommendations were generated.")

            st.caption(
                "Findings are based on observed data patterns. "
                "They do not establish causation. "
                "Management decisions require human review."
            )

            with st.expander("See analytical evidence"):
                st.json(report.get("analytical_results", {}))
                st.write("Data applicability")
                st.json(report.get("parameter_applicability", []))

    except Exception as error:
        st.error("The complaints analysis could not be completed.")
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