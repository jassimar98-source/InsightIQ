
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import fitz
from pathlib import Path

# ---------------- PAGE SETTINGS ----------------

st.set_page_config(
    page_title="InsightIQ",
    page_icon="📊",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>
.stApp {
    background: #F3F6FB;
}
.block-container {
    padding-top: 2rem;
}
h1, h2, h3 {
    color: #17365D;
}
div.stButton > button,
div.stDownloadButton > button {
    background: linear-gradient(90deg, #2563EB, #0D9488);
    color: white !important;
    border: 0;
    border-radius: 9px;
    font-weight: 600;
}
div.stButton > button:hover,
div.stDownloadButton > button:hover {
    background: #17365D;
    color: white !important;
}
[data-testid="stFileUploader"] section {
    background: #E8F1FF;
    border: 2px dashed #3988D6;
    border-radius: 12px;
}
[data-testid="stFileUploader"] button {
    background: #2563EB !important;
    color: white !important;
    border-radius: 8px;
}
[data-testid="stMetric"] {
    background: white;
    border: 1px solid #E2E8F0;
    padding: 15px;
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------

st.title("📊 InsightIQ")
st.caption("Interactive Business Intelligence & Data Analytics Platform")
st.divider()

# ---------------- NAVIGATION ----------------

home, analytics, powerbi = st.tabs([
    "🏠 Home",
    "📁 Dynamic Analytics",
    "📊 Power BI Dashboard"
])

# ==================================================
# HOME
# ==================================================

with home:
    st.header("Welcome to InsightIQ")
    st.write(
        "Turn raw data into meaningful insights with "
        "interactive analytics and business intelligence."
    )

    c1, c2 = st.columns(2)

    with c1:
        st.subheader("📁 Dynamic Analytics")
        st.write("""
        - Upload your own CSV and Excel files.
        - Explore datasets and statistics.
        - Detect missing values and duplicates.
        - Create interactive charts.
        - Clean and download processed data.
        """)

    with c2:
        st.subheader("📊 Power BI Dashboard")
        st.write("""
        - FMCG sales analysis.
        - Revenue and profit indicators.
        - Monthly sales trends.
        - Power BI report preview.
        - Downloadable PDF and PBIX files.
        """)

    st.divider()
    st.subheader("Platform Overview")

    a, b, c, d = st.columns(4)
    a.metric("Analytics", "Dynamic")
    b.metric("File Support", "CSV / Excel")
    c.metric("Visualizations", "Interactive")
    d.metric("BI Platform", "Power BI")

# ==================================================
# DYNAMIC ANALYTICS
# ==================================================

with analytics:
    st.header("📁 Upload & Analyze Your Data")
    st.write("Upload a dataset to automatically explore and analyze it.")

    uploaded = st.file_uploader(
        "Choose your CSV or Excel file",
        type=["csv", "xlsx", "xls"],
        key="dataset_upload"
    )

    if uploaded is not None:
        try:
            if uploaded.name.lower().endswith(".csv"):
                try:
                    df = pd.read_csv(uploaded)
                except UnicodeDecodeError:
                    uploaded.seek(0)
                    df = pd.read_csv(uploaded, encoding="latin-1")
            else:
                df = pd.read_excel(uploaded)

            if df.empty:
                st.warning("The uploaded dataset is empty.")
            else:
                st.success("Dataset uploaded successfully!")

                st.subheader("📌 Dataset Overview")

                c1, c2, c3, c4 = st.columns(4)
                c1.metric("Total Rows", f"{len(df):,}")
                c2.metric("Total Columns", len(df.columns))
                c3.metric("Missing Values", int(df.isna().sum().sum()))
                c4.metric("Duplicate Rows", int(df.duplicated().sum()))

                st.divider()
                st.subheader("📋 Data Preview")
                st.dataframe(df.head(100), use_container_width=True)

                st.subheader("📈 Statistical Summary")
                st.dataframe(
                    df.describe(include="all").T,
                    use_container_width=True
                )

                st.divider()
                st.subheader("📊 Interactive Charts")

                numeric = df.select_dtypes(
                    include=np.number
                ).columns.tolist()

                categorical = df.select_dtypes(
                    include=["object", "category", "bool"]
                ).columns.tolist()

                chart = st.selectbox(
                    "Choose a chart",
                    ["Bar Chart", "Line Chart", "Histogram",
                     "Pie Chart", "Scatter Plot", "Box Plot"]
                )

                if chart == "Histogram":
                    if numeric:
                        col = st.selectbox("Choose a column", numeric)
                        fig = px.histogram(df, x=col, title=f"Distribution of {col}")
                        st.plotly_chart(fig, use_container_width=True)
                    else:
                        st.info("No numerical columns found.")

                elif chart == "Pie Chart":
                    if categorical:
                        col = st.selectbox("Choose a category", categorical)
                        counts = df[col].astype(str).value_counts().head(15)
                        chart_df = counts.rename_axis(col).reset_index(name="Count")
                        fig = px.pie(
                            chart_df, names=col, values="Count",
                            title=f"Distribution of {col}"
                        )
                        st.plotly_chart(fig, use_container_width=True)
                    else:
                        st.info("No categorical columns found.")

                elif chart in ["Bar Chart", "Line Chart"]:
                    if categorical and numeric:
                        x = st.selectbox("Choose category", categorical)
                        y = st.selectbox("Choose numerical column", numeric)
                        chart_df = df.groupby(x, dropna=False)[y].sum().reset_index()
                        if chart == "Bar Chart":
                            fig = px.bar(chart_df, x=x, y=y, title=f"{y} by {x}")
                        else:
                            fig = px.line(chart_df, x=x, y=y, title=f"{y} by {x}")
                        st.plotly_chart(fig, use_container_width=True)
                    else:
                        st.info("This chart needs categorical and numerical columns.")

                elif chart == "Scatter Plot":
                    if len(numeric) >= 2:
                        x = st.selectbox("X-axis", numeric)
                        y = st.selectbox("Y-axis", numeric, index=1)
                        fig = px.scatter(df, x=x, y=y, title=f"{y} vs {x}")
                        st.plotly_chart(fig, use_container_width=True)
                    else:
                        st.info("At least two numerical columns are required.")

                elif chart == "Box Plot":
                    if numeric:
                        col = st.selectbox("Choose numerical column", numeric)
                        fig = px.box(df, y=col, title=f"Box Plot of {col}")
                        st.plotly_chart(fig, use_container_width=True)
                    else:
                        st.info("No numerical columns found.")

                st.divider()
                st.subheader("🔍 Data Quality Report")

                quality = pd.DataFrame({
                    "Column": df.columns,
                    "Data Type": df.dtypes.astype(str).values,
                    "Missing Values": df.isna().sum().values,
                    "Unique Values": df.nunique().values
                })
                st.dataframe(quality, use_container_width=True)

                st.divider()
                st.subheader("🧹 Basic Data Cleaning")

                clean_df = df.copy()

                if st.checkbox("Remove duplicate rows"):
                    clean_df = clean_df.drop_duplicates()

                if st.checkbox("Fill missing numerical values with median"):
                    for col in clean_df.select_dtypes(include=np.number).columns:
                        median = clean_df[col].median()
                        if pd.notna(median):
                            clean_df[col] = clean_df[col].fillna(median)

                st.write("Rows in processed dataset:", len(clean_df))

                csv = clean_df.to_csv(index=False).encode("utf-8")

                st.download_button(
                    "⬇️ Download Processed Dataset",
                    data=csv,
                    file_name="InsightIQ_Cleaned_Data.csv",
                    mime="text/csv"
                )

        except Exception as e:
            st.error(f"Could not read this file: {e}")

    else:
        st.info("Choose a CSV or Excel file above to get started.")

# ==================================================
# POWER BI DASHBOARD
# ==================================================

with powerbi:
    st.header("📊 FMCG Sales Dashboard")
    st.write(
        "Retail FMCG Sales Dataset 2024 | "
        "Business Intelligence Report"
    )

    # Locate PowerBI folder
    app_folder = Path(__file__).resolve().parent

    possible_folders = [
        app_folder.parent / "PowerBI",
        app_folder / "PowerBI",
        app_folder.parent / "powerbi"
    ]

    powerbi_folder = next(
        (folder for folder in possible_folders if folder.exists()),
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

    st.subheader("Business Performance")

    a, b, c, d = st.columns(4)
    a.metric("Total Revenue", "39.34 M")
    b.metric("Report", "FMCG 2024")
    c.metric("Platform", "Power BI")
    d.metric("Analysis", "Sales")

    st.divider()
    st.subheader("📄 Dashboard Preview")

    if pdf_file:
        try:
            document = fitz.open(str(pdf_file))
            page = document.load_page(0)
            pix = page.get_pixmap(matrix=fitz.Matrix(2, 2), alpha=False)
            image_bytes = pix.tobytes("png")

            st.image(
                image_bytes,
                caption="InsightIQ - FMCG Power BI Dashboard",
                use_container_width=True
            )

            document.close()

            with open(pdf_file, "rb") as file:
                st.download_button(
                    "⬇️ Download Power BI PDF Report",
                    data=file.read(),
                    file_name=pdf_file.name,
                    mime="application/pdf"
                )

        except Exception as e:
            st.error(f"PDF preview error: {e}")
            st.download_button(
                "⬇️ Download PDF",
                data=pdf_file.read_bytes(),
                file_name=pdf_file.name,
                mime="application/pdf"
            )
    else:
        st.warning(
            "PDF not found. Check that your PowerBI folder "
            "is in the repository root and contains a PDF file."
        )

    st.divider()
    st.subheader("💻 Power BI Desktop Project")

    if pbix_file:
        st.download_button(
            "⬇️ Download Power BI Project (.PBIX)",
            data=pbix_file.read_bytes(),
            file_name=pbix_file.name,
            mime="application/octet-stream"
        )
    else:
        st.warning(
            "PBIX file not found. Check that your PowerBI folder "
            "contains a .pbix file."
        )

# ---------------- FOOTER ----------------

st.divider()
st.caption("InsightIQ | Turning Data into Decisions.")
