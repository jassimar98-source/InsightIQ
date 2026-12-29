
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from pathlib import Path

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="InsightIQ | Data Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- DESIGN ----------------
st.markdown("""
<style>
.stApp {
    background-color: #F4F7FB;
    color: #172B4D;
}
[data-testid="stSidebar"] {
    background: #101D35;
}
[data-testid="stSidebar"] * {
    color: white !important;
}
.hero {
    background: linear-gradient(120deg, #10213D, #174A75, #087E8B);
    padding: 35px;
    border-radius: 16px;
    color: white;
    margin-bottom: 25px;
}
.hero h1 {
    font-size: 42px;
    margin-bottom: 8px;
}
.hero p {
    font-size: 17px;
    color: #E2EDF7;
}
.section {
    background: white;
    padding: 22px;
    border-radius: 13px;
    border: 1px solid #E3EAF2;
    margin-bottom: 18px;
}
div[data-testid="stMetric"] {
    background: white;
    padding: 17px;
    border-radius: 12px;
    border: 1px solid #E3EAF2;
}
.stButton button, .stDownloadButton button {
    background: #176B87;
    color: white;
    border-radius: 8px;
    border: none;
}
.stButton button:hover, .stDownloadButton button:hover {
    background: #104D68;
    color: white;
}
h1, h2, h3 {
    color: #142D4E;
}
</style>
""", unsafe_allow_html=True)

# ---------------- FILE LOCATIONS ----------------
APP_FOLDER = Path(__file__).resolve().parent
ROOT_FOLDER = APP_FOLDER.parent

possible_powerbi_folders = [
    ROOT_FOLDER / "PowerBI",
    APP_FOLDER / "PowerBI",
    ROOT_FOLDER / "powerbi",
    APP_FOLDER / "powerbi"
]

POWERBI_FOLDER = next(
    (folder for folder in possible_powerbi_folders if folder.exists()),
    ROOT_FOLDER / "PowerBI"
)

pdf_files = list(POWERBI_FOLDER.glob("*.pdf")) if POWERBI_FOLDER.exists() else []
pbix_files = list(POWERBI_FOLDER.glob("*.pbix")) if POWERBI_FOLDER.exists() else []

# ---------------- HEADER ----------------
st.markdown("""
<div class="hero">
    <h1>📊 InsightIQ</h1>
    <p>Interactive Business Intelligence & Data Analytics Platform</p>
    <p>Transform raw data into meaningful business insights.</p>
</div>
""", unsafe_allow_html=True)

# ---------------- NAVIGATION ----------------
st.sidebar.title("INSIGHTIQ")
st.sidebar.markdown("---")
page = st.sidebar.radio(
    "Navigation",
    ["Home", "Dynamic Analytics", "Power BI Dashboard"]
)
st.sidebar.markdown("---")
st.sidebar.caption("Data Analytics | Business Intelligence")

# =====================================================
# HOME
# =====================================================
if page == "Home":

    st.title("Welcome to InsightIQ")
    st.write(
        "InsightIQ is an interactive analytics platform that combines "
        "Python-based data analysis with Power BI business intelligence."
    )

    st.markdown("### Platform Features")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="section">
            <h3>📁 Dynamic Analytics</h3>
            Upload CSV and Excel datasets, explore information,
            generate statistics, visualize data and perform
            basic data cleaning.
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="section">
            <h3>📈 Power BI Dashboard</h3>
            Access the FMCG sales business intelligence report
            and download the Power BI project files.
        </div>
        """, unsafe_allow_html=True)

    st.markdown("### Technologies Used")
    st.write(
        "Python | Streamlit | Pandas | NumPy | Plotly | Power BI | DAX"
    )

# =====================================================
# DYNAMIC ANALYTICS
# =====================================================
elif page == "Dynamic Analytics":

    st.title("📊 Dynamic Data Analytics")
    st.write("Upload your dataset to begin exploring and analyzing your data.")

    uploaded_file = st.file_uploader(
        "Upload CSV or Excel File",
        type=["csv", "xlsx", "xls"]
    )

    if uploaded_file is not None:

        try:
            if uploaded_file.name.lower().endswith(".csv"):
                try:
                    df = pd.read_csv(uploaded_file)
                except UnicodeDecodeError:
                    uploaded_file.seek(0)
                    df = pd.read_csv(uploaded_file, encoding="latin1")
            else:
                df = pd.read_excel(uploaded_file)

            if df.empty:
                st.warning("The uploaded dataset is empty.")
                st.stop()

            st.success("Dataset uploaded successfully!")

            # KPIs
            st.markdown("### Dataset Overview")

            c1, c2, c3, c4 = st.columns(4)

            c1.metric("Total Rows", f"{df.shape[0]:,}")
            c2.metric("Total Columns", f"{df.shape[1]:,}")
            c3.metric("Missing Values", f"{int(df.isnull().sum().sum()):,}")
            c4.metric("Duplicate Rows", f"{int(df.duplicated().sum()):,}")

            tab1, tab2, tab3, tab4 = st.tabs([
                "Data Preview",
                "Statistics",
                "Visualizations",
                "Data Cleaning"
            ])

            # DATA PREVIEW
            with tab1:
                st.subheader("Dataset Preview")
                st.dataframe(df.head(100), use_container_width=True)

                st.subheader("Column Information")

                info_df = pd.DataFrame({
                    "Column": df.columns,
                    "Data Type": df.dtypes.astype(str).values,
                    "Missing Values": df.isnull().sum().values,
                    "Unique Values": df.nunique().values
                })

                st.dataframe(info_df, use_container_width=True)

            # STATISTICS
            with tab2:
                st.subheader("Statistical Summary")

                st.dataframe(
                    df.describe(include="all").T,
                    use_container_width=True
                )

            # VISUALIZATIONS
            with tab3:
                st.subheader("Interactive Data Visualization")

                numeric_cols = df.select_dtypes(
                    include=np.number
                ).columns.tolist()

                all_cols = df.columns.tolist()

                if len(all_cols) > 0:

                    chart_type = st.selectbox(
                        "Select Chart Type",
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
                        column = st.selectbox(
                            "Select Column",
                            numeric_cols
                        ) if numeric_cols else None

                        if column:
                            fig = px.histogram(
                                df,
                                x=column,
                                title=f"Distribution of {column}",
                                template="plotly_white"
                            )
                            st.plotly_chart(fig, use_container_width=True)

                    elif chart_type == "Pie Chart":
                        column = st.selectbox(
                            "Select Column",
                            all_cols
                        )

                        pie_data = df[column].value_counts().head(15).reset_index()
                        pie_data.columns = ["Category", "Count"]

                        fig = px.pie(
                            pie_data,
                            names="Category",
                            values="Count",
                            title=f"Distribution of {column}",
                            template="plotly_white"
                        )
                        st.plotly_chart(fig, use_container_width=True)

                    elif chart_type in ["Bar Chart", "Line Chart"]:
                        if len(all_cols) >= 1:
                            x_col = st.selectbox("X Axis", all_cols)

                            y_options = [
                                col for col in numeric_cols
                                if col != x_col
                            ]

                            if y_options:
                                y_col = st.selectbox("Y Axis", y_options)

                                if chart_type == "Bar Chart":
                                    fig = px.bar(
                                        df,
                                        x=x_col,
                                        y=y_col,
                                        title=f"{y_col} by {x_col}",
                                        template="plotly_white"
                                    )
                                else:
                                    fig = px.line(
                                        df,
                                        x=x_col,
                                        y=y_col,
                                        title=f"{y_col} by {x_col}",
                                        template="plotly_white"
                                    )

                                st.plotly_chart(fig, use_container_width=True)
                            else:
                                st.info("A numeric column is required for the Y axis.")

                    elif chart_type == "Scatter Plot":
                        if len(numeric_cols) >= 2:
                            x_col = st.selectbox("X Axis", numeric_cols)
                            y_options = [c for c in numeric_cols if c != x_col]
                            y_col = st.selectbox("Y Axis", y_options)

                            fig = px.scatter(
                                df,
                                x=x_col,
                                y=y_col,
                                title=f"{x_col} vs {y_col}",
                                template="plotly_white"
                            )
                            st.plotly_chart(fig, use_container_width=True)
                        else:
                            st.info("At least two numeric columns are required.")

                    elif chart_type == "Box Plot":
                        if numeric_cols:
                            column = st.selectbox("Select Column", numeric_cols)

                            fig = px.box(
                                df,
                                y=column,
                                title=f"Box Plot of {column}",
                                template="plotly_white"
                            )
                            st.plotly_chart(fig, use_container_width=True)
                        else:
                            st.info("No numeric columns are available.")

            # DATA CLEANING
            with tab4:
                st.subheader("Data Quality & Cleaning")

                st.write("Missing values in each column:")
                st.dataframe(
                    df.isnull().sum().reset_index().rename(
                        columns={"index": "Column", 0: "Missing Values"}
                    ),
                    use_container_width=True
                )

                cleaned_df = df.copy()

                if st.checkbox("Remove Duplicate Rows"):
                    cleaned_df = cleaned_df.drop_duplicates()

                if st.checkbox("Fill Missing Numeric Values with Median"):
                    numeric_columns = cleaned_df.select_dtypes(
                        include=np.number
                    ).columns

                    for col in numeric_columns:
                        if cleaned_df[col].isnull().any():
                            cleaned_df[col] = cleaned_df[col].fillna(
                                cleaned_df[col].median()
                            )

                st.metric(
                    "Rows After Cleaning",
                    f"{len(cleaned_df):,}"
                )

                csv_data = cleaned_df.to_csv(index=False).encode("utf-8")

                st.download_button(
                    "⬇️ Download Cleaned Dataset",
                    data=csv_data,
                    file_name="InsightIQ_Cleaned_Data.csv",
                    mime="text/csv"
                )

        except Exception as e:
            st.error(f"Unable to process this file: {e}")

    else:
        st.info("Upload a CSV or Excel file to start your analysis.")

# =====================================================
# POWER BI DASHBOARD
# =====================================================
elif page == "Power BI Dashboard":

    st.title("📈 Power BI Business Intelligence Dashboard")

    st.write(
        "Explore the FMCG Sales Analysis project developed using "
        "Microsoft Power BI and the Retail FMCG Sales Dataset 2024."
    )

    st.markdown("### FMCG Sales Analysis")

    st.markdown("""
    <div class="section">
        <h3>Business Intelligence Report</h3>
        <p>
        This dashboard focuses on analyzing FMCG sales performance,
        revenue trends, transactions, units sold and profit.
        </p>
        <p><b>Dataset:</b> Retail FMCG Sales Dataset 2024</p>
        <p><b>Tool:</b> Microsoft Power BI</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Key Performance Indicators")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Revenue", "39.34 M")
    col2.metric("Total Transactions", "FMCG Sales")
    col3.metric("Total Units Sold", "Sales Analysis")
    col4.metric("Total Profit", "Business KPI")

    st.markdown("### Project Files")

    if pdf_files:
        for pdf in pdf_files:
            with open(pdf, "rb") as file:
                st.download_button(
                    label=f"⬇️ Download PDF Report – {pdf.name}",
                    data=file.read(),
                    file_name=pdf.name,
                    mime="application/pdf",
                    key=f"pdf_{pdf.name}"
                )
    else:
        st.warning(
            "PDF report not found. Upload your PDF file into the "
            "PowerBI folder in your GitHub repository."
        )

    if pbix_files:
        for pbix in pbix_files:
            with open(pbix, "rb") as file:
                st.download_button(
                    label=f"⬇️ Download Power BI Project – {pbix.name}",
                    data=file.read(),
                    file_name=pbix.name,
                    mime="application/octet-stream",
                    key=f"pbix_{pbix.name}"
                )
    else:
        st.warning(
            "PBIX file not found. Upload your Power BI file into the "
            "PowerBI folder in your GitHub repository."
        )

    st.caption(
        "The Power BI report files are available for download above."
    )

# ---------------- END ----------------
