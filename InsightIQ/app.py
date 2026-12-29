```python
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import base64
from pathlib import Path

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="InsightIQ | Data Analytics",
    page_icon="📊",
    layout="wide"
)

# ---------------- CUSTOM DESIGN ----------------

st.markdown("""
<style>
.stApp {
    background-color: #F4F7FB;
}

.main-title {
    font-size: 38px;
    font-weight: 800;
    color: #142B4A;
}

.subtitle {
    color: #64748B;
    font-size: 16px;
}

div.stButton > button,
div.stDownloadButton > button {
    background: linear-gradient(90deg, #2563EB, #0D9488);
    color: white !important;
    border: none;
    border-radius: 9px;
    font-weight: 600;
    padding: 10px 18px;
}

div.stButton > button:hover,
div.stDownloadButton > button:hover {
    background: #142B4A;
    color: white !important;
    border: none;
}

[data-testid="stFileUploader"] section {
    background-color: #EAF2FF;
    border: 2px dashed #3988D6;
    border-radius: 12px;
}

[data-testid="stFileUploader"] button {
    background-color: #2563EB !important;
    color: white !important;
    border-radius: 8px;
    border: none;
}

[data-testid="stMetric"] {
    background: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #E2E8F0;
}

h1, h2, h3 {
    color: #142B4A;
}
</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------

st.markdown('<div class="main-title">📊 InsightIQ</div>',
            unsafe_allow_html=True)

st.markdown(
    '<div class="subtitle">Interactive Business Intelligence & Data Analytics Platform</div>',
    unsafe_allow_html=True
)

st.write("")


# ---------------- NAVIGATION ----------------

home_tab, analysis_tab, powerbi_tab = st.tabs([
    "🏠 Home",
    "📁 Upload & Analyze",
    "📊 Power BI Dashboard"
])


# ---------------- HOME ----------------

with home_tab:

    st.subheader("Welcome to InsightIQ")

    st.write(
        "Transform raw data into meaningful insights with "
        "interactive analytics and business intelligence."
    )

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 📁 Dynamic Data Analytics")
        st.write("""
        - Upload CSV and Excel files.
        - Explore your datasets.
        - Generate statistical summaries.
        - Identify missing values and duplicates.
        - Create interactive charts.
        - Download processed data.
        """)

    with col2:
        st.markdown("### 📊 Power BI Business Intelligence")
        st.write("""
        - FMCG sales performance analysis.
        - Revenue and profit analysis.
        - Monthly sales trends.
        - Business performance indicators.
        - Interactive Power BI report.
        """)

    st.divider()

    st.subheader("Platform Features")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Analytics", "Dynamic")
    c2.metric("Visualization", "Interactive")
    c3.metric("Data Support", "CSV / Excel")
    c4.metric("BI Tool", "Power BI")


# ---------------- UPLOAD & ANALYZE ----------------

with analysis_tab:

    st.subheader("Upload Your Dataset")

    st.write("Upload your own CSV or Excel file to start analysing data.")

    uploaded_file = st.file_uploader(
        "Choose your dataset",
        type=["csv", "xlsx"]
    )

    if uploaded_file is not None:

        try:
            if uploaded_file.name.endswith(".csv"):
                df = pd.read_csv(uploaded_file)
            else:
                df = pd.read_excel(uploaded_file)

            st.success("Dataset uploaded successfully!")

            st.subheader("Dataset Overview")

            col1, col2, col3, col4 = st.columns(4)

            col1.metric("Total Rows", f"{df.shape[0]:,}")
            col2.metric("Total Columns", df.shape[1])
            col3.metric("Missing Values", int(df.isnull().sum().sum()))
            col4.metric("Duplicate Rows", int(df.duplicated().sum()))

            st.divider()

            # DATA PREVIEW

            st.subheader("📋 Data Preview")

            st.dataframe(df.head(100), use_container_width=True)

            # SUMMARY

            st.subheader("📈 Statistical Summary")

            st.dataframe(
                df.describe(include="all").T,
                use_container_width=True
            )

            # CHARTS

            st.divider()
            st.subheader("📊 Interactive Data Visualization")

            numeric_cols = df.select_dtypes(
                include=np.number
            ).columns.tolist()

            categorical_cols = df.select_dtypes(
                include=["object", "category", "bool"]
            ).columns.tolist()

            chart_type = st.selectbox(
                "Select Chart Type",
                ["Bar Chart", "Line Chart", "Histogram",
                 "Pie Chart", "Scatter Plot", "Box Plot"]
            )

            if chart_type == "Histogram":

                if numeric_cols:
                    col = st.selectbox("Select Column", numeric_cols)
                    fig = px.histogram(df, x=col, title=f"Distribution of {col}")
                    st.plotly_chart(fig, use_container_width=True)
                else:
                    st.info("No numerical columns available.")

            elif chart_type == "Pie Chart":

                if categorical_cols:
                    col = st.selectbox("Select Category", categorical_cols)
                    counts = df[col].value_counts().head(15).reset_index()
                    counts.columns = [col, "Count"]

                    fig = px.pie(
                        counts,
                        names=col,
                        values="Count",
                        title=f"Distribution of {col}"
                    )
                    st.plotly_chart(fig, use_container_width=True)
                else:
                    st.info("No categorical columns available.")

            elif chart_type in ["Bar Chart", "Line Chart"]:

                if categorical_cols and numeric_cols:

                    x = st.selectbox("Select Category / X-axis", categorical_cols)
                    y = st.selectbox("Select Numerical / Y-axis", numeric_cols)

                    if chart_type == "Bar Chart":
                        fig = px.bar(df, x=x, y=y, title=f"{y} by {x}")
                    else:
                        fig = px.line(df, x=x, y=y, title=f"{y} by {x}")

                    st.plotly_chart(fig, use_container_width=True)

                else:
                    st.info("This chart requires categorical and numerical columns.")

            elif chart_type == "Scatter Plot":

                if len(numeric_cols) >= 2:

                    x = st.selectbox("Select X-axis", numeric_cols)
                    y = st.selectbox("Select Y-axis", numeric_cols, index=1)

                    fig = px.scatter(df, x=x, y=y, title=f"{y} vs {x}")
                    st.plotly_chart(fig, use_container_width=True)

                else:
                    st.info("At least two numerical columns are required.")

            elif chart_type == "Box Plot":

                if numeric_cols:
                    col = st.selectbox("Select Numerical Column", numeric_cols)
                    fig = px.box(df, y=col, title=f"Box Plot of {col}")
                    st.plotly_chart(fig, use_container_width=True)
                else:
                    st.info("No numerical columns available.")

            # DATA QUALITY

            st.divider()
            st.subheader("🔍 Data Quality Report")

            quality = pd.DataFrame({
                "Column": df.columns,
                "Missing Values": df.isnull().sum().values,
                "Data Type": df.dtypes.astype(str).values,
                "Unique Values": df.nunique().values
            })

            st.dataframe(quality, use_container_width=True)

            # CLEANING

            st.divider()
            st.subheader("🧹 Basic Data Cleaning")

            clean_df = df.copy()

            remove_duplicates = st.checkbox("Remove duplicate rows")

            if remove_duplicates:
                clean_df = clean_df.drop_duplicates()

            fill_missing = st.checkbox(
                "Fill missing numerical values with median"
            )

            if fill_missing:
                for col in clean_df.select_dtypes(include=np.number).columns:
                    clean_df[col] = clean_df[col].fillna(clean_df[col].median())

            st.write("Rows after cleaning:", len(clean_df))

            csv_data = clean_df.to_csv(index=False).encode("utf-8")

            st.download_button(
                "⬇️ Download Processed Dataset",
                data=csv_data,
                file_name="InsightIQ_Cleaned_Data.csv",
                mime="text/csv"
            )

        except Exception as e:
            st.error(f"Unable to process this file: {e}")

    else:
        st.info("Upload a CSV or Excel file to begin your analysis.")


# ---------------- POWER BI DASHBOARD ----------------

with powerbi_tab:

    st.subheader("📊 FMCG Sales Dashboard")

    st.write(
        "Explore the Power BI business intelligence report "
        "developed using the Retail FMCG Sales Dataset 2024."
    )

    # Find Power BI files in the repository

    app_folder = Path(__file__).resolve().parent

    possible_folders = [
        app_folder.parent / "PowerBI",
        app_folder / "PowerBI",
        app_folder.parent / "InsightIQ" / "PowerBI"
    ]

    pdf_file = None
    pbix_file = None

    for folder in possible_folders:
        if folder.exists():
            pdf_files = list(folder.glob("*.pdf"))
            pbix_files = list(folder.glob("*.pbix"))

            if pdf_files and pdf_file is None:
                pdf_file = pdf_files[0]

            if pbix_files and pbix_file is None:
                pbix_file = pbix_files[0]

    st.markdown("### Business Performance Indicators")

    a, b, c, d = st.columns(4)

    a.metric("Total Revenue", "39.34 M")
    b.metric("Analysis", "FMCG Sales")
    c.metric("Platform", "Power BI")
    d.metric("Report", "2024")

    st.divider()

    st.markdown("### 📄 Power BI Report")

    if pdf_file:

        with open(pdf_file, "rb") as f:
            pdf_bytes = f.read()

        pdf_base64 = base64.b64encode(pdf_bytes).decode("utf-8")

        st.download_button(
            "⬇️ Download Power BI Report (PDF)",
            data=pdf_bytes,
            file_name=pdf_file.name,
            mime="application/pdf"
        )

        st.markdown("#### Dashboard Preview")

        pdf_display = f"""
        <iframe
            src="data:application/pdf;base64,{pdf_base64}"
            width="100%"
            height="650"
            type="application/pdf">
        </iframe>
        """

        st.components.v1.html(
            pdf_display,
            height=670,
            scrolling=True
        )

    else:
        st.warning(
            "PDF not found. Please check that your PowerBI folder "
            "contains the report PDF."
        )

    st.divider()

    st.markdown("### 💻 Power BI Desktop File")

    if pbix_file:

        with open(pbix_file, "rb") as f:
            pbix_bytes = f.read()

        st.download_button(
            "⬇️ Download Power BI Project (.PBIX)",
            data=pbix_bytes,
            file_name=pbix_file.name,
            mime="application/octet-stream"
        )

    else:
        st.warning(
            "PBIX file not found. Please check your PowerBI folder."
        )


# ---------------- FOOTER ----------------

st.divider()

st.markdown(
    "<center>© 2026 InsightIQ | Turning Data into Decisions.</center>",
    unsafe_allow_html=True
)
```
