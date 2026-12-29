
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import base64
from pathlib import Path

# ================= PAGE CONFIG =================

st.set_page_config(
    page_title="InsightIQ | Analytics Platform",
    page_icon="📊",
    layout="wide"
)

# ================= PROFESSIONAL UI =================

st.markdown("""
<style>
.stApp {
    background-color: #F4F7FC;
    color: #1E293B;
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

.hero {
    background: linear-gradient(120deg, #142B4A, #1D4E89, #087F8C);
    padding: 30px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
}

.hero h1 {
    color: white !important;
    font-size: 40px;
    margin-bottom: 5px;
}

.hero p {
    color: #E0ECF8;
    font-size: 16px;
}

h1, h2, h3 {
    color: #17365D;
}

div.stButton > button,
div.stDownloadButton > button {
    background: linear-gradient(90deg, #2563EB, #0D9488);
    color: white !important;
    border: none;
    border-radius: 9px;
    font-weight: 600;
    min-height: 42px;
}

div.stButton > button:hover,
div.stDownloadButton > button:hover {
    background: #17365D;
    color: white !important;
    border: none;
}

[data-testid="stFileUploader"] section {
    background: #EAF2FF;
    border: 2px dashed #3988D6;
    border-radius: 14px;
}

[data-testid="stFileUploader"] button {
    background: #2563EB !important;
    color: white !important;
    border: none !important;
    border-radius: 8px !important;
}

[data-testid="stMetric"] {
    background: white;
    padding: 17px;
    border: 1px solid #E2E8F0;
    border-radius: 12px;
}

[data-testid="stTabs"] button {
    font-weight: 600;
}

.footer {
    text-align: center;
    color: #64748B;
    padding: 20px;
    font-size: 14px;
}
</style>
""", unsafe_allow_html=True)


# ================= HEADER =================

st.markdown("""
<div class="hero">
    <h1>📊 InsightIQ</h1>
    <p>Interactive Business Intelligence & Data Analytics Platform</p>
    <p>Transform your data into meaningful business insights.</p>
</div>
""", unsafe_allow_html=True)


# ================= NAVIGATION =================

home_tab, analytics_tab, powerbi_tab = st.tabs([
    "🏠 Home",
    "📁 Dynamic Analytics",
    "📊 Power BI Dashboard"
])


# ==================================================
# HOME PAGE
# ==================================================

with home_tab:

    st.header("Welcome to InsightIQ")

    st.write(
        "A unified analytics platform combining dynamic "
        "data exploration with business intelligence."
    )

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📁 Dynamic Data Analytics")
        st.write("""
        - Upload CSV and Excel datasets.
        - Explore data through interactive tables.
        - Generate statistical summaries.
        - Identify missing values and duplicates.
        - Create interactive visualizations.
        - Download cleaned datasets.
        """)

    with col2:
        st.subheader("📊 Power BI Business Intelligence")
        st.write("""
        - FMCG sales performance analysis.
        - Revenue and profit indicators.
        - Monthly sales analysis.
        - Business intelligence report preview.
        - Downloadable PDF and Power BI project.
        """)

    st.divider()

    st.subheader("Platform Highlights")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Data Analysis", "Dynamic")
    c2.metric("File Formats", "CSV / Excel")
    c3.metric("Visualizations", "Interactive")
    c4.metric("BI Platform", "Power BI")

    st.divider()

    st.subheader("Our Objective")

    st.write(
        "InsightIQ aims to simplify data analysis by allowing "
        "users to upload datasets, explore patterns, identify "
        "data-quality issues and understand business performance "
        "through meaningful visualizations."
    )


# ==================================================
# DYNAMIC ANALYTICS
# ==================================================

with analytics_tab:

    st.header("📁 Dynamic Data Analytics")

    st.write(
        "Upload your own dataset to explore, analyze and visualize it."
    )

    uploaded_file = st.file_uploader(
        "Upload your dataset",
        type=["csv", "xlsx", "xls"],
        key="insightiq_upload"
    )

    if uploaded_file is not None:

        try:

            if uploaded_file.name.lower().endswith(".csv"):

                try:
                    df = pd.read_csv(uploaded_file)
                except UnicodeDecodeError:
                    uploaded_file.seek(0)
                    df = pd.read_csv(
                        uploaded_file,
                        encoding="latin-1"
                    )

            else:
                df = pd.read_excel(uploaded_file)

            if df.empty:
                st.warning("The uploaded dataset is empty.")

            else:

                st.success("Dataset uploaded successfully!")

                # DATASET KPIs

                st.subheader("📌 Dataset Overview")

                c1, c2, c3, c4 = st.columns(4)

                c1.metric("Total Rows", f"{len(df):,}")
                c2.metric("Total Columns", len(df.columns))
                c3.metric(
                    "Missing Values",
                    f"{int(df.isna().sum().sum()):,}"
                )
                c4.metric(
                    "Duplicate Rows",
                    f"{int(df.duplicated().sum()):,}"
                )

                st.divider()

                # DATA PREVIEW

                st.subheader("📋 Dataset Preview")

                st.dataframe(
                    df.head(100),
                    use_container_width=True
                )

                # STATISTICS

                st.subheader("📈 Statistical Summary")

                st.dataframe(
                    df.describe(include="all").T,
                    use_container_width=True
                )

                st.divider()

                # CHARTS

                st.subheader("📊 Interactive Visualizations")

                numeric_cols = df.select_dtypes(
                    include=np.number
                ).columns.tolist()

                categorical_cols = df.select_dtypes(
                    include=["object", "category", "bool"]
                ).columns.tolist()

                chart_type = st.selectbox(
                    "Select Visualization",
                    [
                        "Bar Chart",
                        "Line Chart",
                        "Histogram",
                        "Pie Chart",
                        "Scatter Plot",
                        "Box Plot"
                    ]
                )

                if chart_type == "Histogram":

                    if numeric_cols:

                        col = st.selectbox(
                            "Select Numerical Column",
                            numeric_cols
                        )

                        fig = px.histogram(
                            df,
                            x=col,
                            title=f"Distribution of {col}",
                            template="plotly_white"
                        )

                        st.plotly_chart(
                            fig,
                            use_container_width=True
                        )

                    else:
                        st.info("No numerical columns available.")

                elif chart_type == "Pie Chart":

                    if categorical_cols:

                        col = st.selectbox(
                            "Select Category",
                            categorical_cols
                        )

                        counts = (
                            df[col]
                            .fillna("Missing")
                            .astype(str)
                            .value_counts()
                            .head(15)
                            .rename_axis(col)
                            .reset_index(name="Count")
                        )

                        fig = px.pie(
                            counts,
                            names=col,
                            values="Count",
                            title=f"Distribution of {col}",
                            template="plotly_white"
                        )

                        st.plotly_chart(
                            fig,
                            use_container_width=True
                        )

                    else:
                        st.info("No categorical columns available.")

                elif chart_type in ["Bar Chart", "Line Chart"]:

                    if categorical_cols and numeric_cols:

                        x = st.selectbox(
                            "Select Category / X-axis",
                            categorical_cols
                        )

                        y = st.selectbox(
                            "Select Numerical / Y-axis",
                            numeric_cols
                        )

                        chart_df = (
                            df.groupby(x, dropna=False)[y]
                            .sum()
                            .reset_index()
                        )

                        if chart_type == "Bar Chart":

                            fig = px.bar(
                                chart_df,
                                x=x,
                                y=y,
                                title=f"{y} by {x}",
                                template="plotly_white"
                            )

                        else:

                            fig = px.line(
                                chart_df,
                                x=x,
                                y=y,
                                title=f"{y} by {x}",
                                template="plotly_white"
                            )

                        st.plotly_chart(
                            fig,
                            use_container_width=True
                        )

                    else:
                        st.info(
                            "This chart needs both categorical "
                            "and numerical columns."
                        )

                elif chart_type == "Scatter Plot":

                    if len(numeric_cols) >= 2:

                        x = st.selectbox(
                            "Select X-axis",
                            numeric_cols
                        )

                        y_options = [
                            col for col in numeric_cols if col != x
                        ]

                        y = st.selectbox(
                            "Select Y-axis",
                            y_options
                        )

                        fig = px.scatter(
                            df,
                            x=x,
                            y=y,
                            title=f"{y} vs {x}",
                            template="plotly_white"
                        )

                        st.plotly_chart(
                            fig,
                            use_container_width=True
                        )

                    else:
                        st.info(
                            "At least two numerical columns are required."
                        )

                elif chart_type == "Box Plot":

                    if numeric_cols:

                        col = st.selectbox(
                            "Select Numerical Column",
                            numeric_cols
                        )

                        fig = px.box(
                            df,
                            y=col,
                            title=f"Box Plot of {col}",
                            template="plotly_white"
                        )

                        st.plotly_chart(
                            fig,
                            use_container_width=True
                        )

                    else:
                        st.info("No numerical columns available.")

                st.divider()

                # DATA QUALITY

                st.subheader("🔍 Data Quality Report")

                quality_df = pd.DataFrame({
                    "Column": df.columns,
                    "Data Type": df.dtypes.astype(str).values,
                    "Missing Values": df.isna().sum().values,
                    "Unique Values": df.nunique().values
                })

                st.dataframe(
                    quality_df,
                    use_container_width=True
                )

                st.divider()

                # CLEANING

                st.subheader("🧹 Basic Data Cleaning")

                clean_df = df.copy()

                remove_duplicates = st.checkbox(
                    "Remove duplicate rows"
                )

                if remove_duplicates:
                    clean_df = clean_df.drop_duplicates()

                fill_missing = st.checkbox(
                    "Fill missing numerical values with median"
                )

                if fill_missing:

                    for col in clean_df.select_dtypes(
                        include=np.number
                    ).columns:

                        median = clean_df[col].median()

                        if pd.notna(median):
                            clean_df[col] = clean_df[col].fillna(
                                median
                            )

                st.write(
                    f"Rows after cleaning: {len(clean_df):,}"
                )

                csv_data = clean_df.to_csv(
                    index=False
                ).encode("utf-8")

                st.download_button(
                    "⬇️ Download Processed Dataset",
                    data=csv_data,
                    file_name="InsightIQ_Cleaned_Data.csv",
                    mime="text/csv"
                )

        except Exception as e:

            st.error(
                f"Unable to process this dataset: {e}"
            )

    else:

        st.info(
            "Upload a CSV or Excel file to start your analysis."
        )


# ==================================================
# POWER BI DASHBOARD
# ==================================================

with powerbi_tab:

    st.header("📊 Power BI Dashboard")

    st.write(
        "FMCG Sales Analysis | Retail FMCG Sales Dataset 2024"
    )

    # FIND POWER BI FOLDER

    app_folder = Path(__file__).resolve().parent

    possible_paths = [
        app_folder.parent / "PowerBI",
        app_folder / "PowerBI",
        app_folder.parent / "powerbi",
        app_folder / "powerbi"
    ]

    powerbi_folder = next(
        (
            folder for folder in possible_paths
            if folder.is_dir()
        ),
        None
    )

    pdf_file = None
    pbix_file = None

    if powerbi_folder:

        pdf_files = list(powerbi_folder.glob("*.pdf"))
        pbix_files = list(powerbi_folder.glob("*.pbix"))

        if pdf_files:
            pdf_file = pdf_files[0]

        if pbix_files:
            pbix_file = pbix_files[0]

    # POWER BI KPI CARDS

    st.subheader("Business Performance")

    a, b, c, d = st.columns(4)

    a.metric("Total Revenue", "39.34 M")
    b.metric("Business Area", "FMCG")
    c.metric("Report Year", "2024")
    d.metric("Platform", "Power BI")

    st.divider()

    # PDF PREVIEW

    st.subheader("📄 Dashboard Report Preview")

    if pdf_file is not None:

        try:

            pdf_bytes = pdf_file.read_bytes()

            encoded_pdf = base64.b64encode(
                pdf_bytes
            ).decode("utf-8")

            pdf_html = f"""
            <iframe
                src="data:application/pdf;base64,{encoded_pdf}"
                width="100%"
                height="700"
                style="border:1px solid #DCE3ED;
                       border-radius:12px;"
            ></iframe>
            """

            st.components.v1.html(
                pdf_html,
                height=720,
                scrolling=True
            )

            st.download_button(
                "⬇️ Download Power BI PDF Report",
                data=pdf_bytes,
                file_name=pdf_file.name,
                mime="application/pdf"
            )

        except Exception as e:

            st.error(f"PDF preview could not load: {e}")

            st.download_button(
                "⬇️ Download Power BI PDF",
                data=pdf_file.read_bytes(),
                file_name=pdf_file.name,
                mime="application/pdf"
            )

    else:

        st.warning(
            "PDF file not found. Make sure the PowerBI folder "
            "is in the repository root and contains your PDF."
        )

    st.divider()

    # PBIX DOWNLOAD

    st.subheader("💻 Power BI Desktop Project")

    if pbix_file is not None:

        st.write(
            "Download the original Power BI project to open "
            "and explore it in Power BI Desktop."
        )

        st.download_button(
            "⬇️ Download Power BI Project (.PBIX)",
            data=pbix_file.read_bytes(),
            file_name=pbix_file.name,
            mime="application/octet-stream"
        )

    else:

        st.warning(
            "PBIX file not found. Check the PowerBI folder "
            "and make sure your PBIX file is uploaded."
        )


# ================= FOOTER =================

st.divider()

st.markdown("""
<div class="footer">
    <b>InsightIQ</b> | Turning Data into Decisions.<br>
    Made by <b>Jassimar Kaur</b>
</div>
""", unsafe_allow_html=True)
