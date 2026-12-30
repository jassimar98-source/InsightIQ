
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from pathlib import Path

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="InsightIQ | Analytics Platform",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# PROFESSIONAL UI THEME
# =====================================================

st.markdown("""
<style>
.stApp {
    background-color: #F3F6FA;
    color: #172B4D;
}

[data-testid="stHeader"] {
    background: rgba(243,246,250,0.95);
}

[data-testid="stSidebar"] {
    background: #14243D;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

.hero {
    background: linear-gradient(115deg, #10213B, #174D75, #087F8C);
    padding: 34px 38px;
    border-radius: 17px;
    margin-bottom: 25px;
    color: #FFFFFF !important;
}

.hero h1 {
    color: #FFFFFF !important;
    font-size: 42px;
    font-weight: 750;
    margin: 0;
}

.hero p {
    color: #F0F7FC !important;
    font-size: 16px;
}

h1, h2, h3, h4 {
    color: #142D4E !important;
}

p, label, .stMarkdown, .stCaption {
    color: #263B56;
}

[data-testid="stMetric"] {
    background: #FFFFFF;
    padding: 19px;
    border-radius: 13px;
    border: 1px solid #DCE5EF;
    box-shadow: 0 2px 8px rgba(20,45,78,0.04);
}

[data-testid="stMetricLabel"] {
    color: #52657C !important;
}

[data-testid="stMetricValue"] {
    color: #123B60 !important;
}

.stButton > button,
.stDownloadButton > button {
    background: #126B85 !important;
    color: #FFFFFF !important;
    border: 1px solid #126B85 !important;
    border-radius: 8px !important;
    font-weight: 600;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    background: #0D4D67 !important;
    color: #FFFFFF !important;
    border-color: #0D4D67 !important;
}

[data-testid="stFileUploader"] {
    background: #FFFFFF;
    border: 2px dashed #3483A1;
    border-radius: 12px;
    padding: 15px;
}

[data-testid="stFileUploader"] * {
    color: #183A59 !important;
}

[data-testid="stFileUploader"] button {
    background: #126B85 !important;
    color: #FFFFFF !important;
}

.stTabs [data-baseweb="tab"] {
    color: #23415E !important;
    font-weight: 600;
}

.stTabs [aria-selected="true"] {
    color: #087F8C !important;
}

[data-baseweb="select"] > div,
[data-baseweb="input"] > div {
    background: #FFFFFF !important;
    color: #172B4D !important;
    border-color: #C7D5E4 !important;
}

[data-testid="stDataFrame"] {
    border: 1px solid #DCE5EF;
    border-radius: 10px;
}

.info-card {
    background: #FFFFFF;
    border: 1px solid #DCE5EF;
    border-radius: 13px;
    padding: 22px;
    margin-bottom: 15px;
}

.info-card h3 {
    color: #174D75 !important;
}

.small-note {
    color: #60738A;
    font-size: 13px;
}

hr {
    border-color: #DCE5EF;
}
</style>
""", unsafe_allow_html=True)


# =====================================================
# SAMPLE FMCG DATASET
# =====================================================

@st.cache_data
def create_sample_data():

    rng = np.random.default_rng(42)
    n = 1200

    dates = pd.to_datetime(
        rng.choice(
            pd.date_range("2024-01-01", "2024-12-31"),
            n
        )
    )

    categories = [
        "Beverages", "Snacks", "Dairy",
        "Personal Care", "Household", "Packaged Food"
    ]

    cities = [
        "Chandigarh", "Mohali", "Delhi",
        "Ludhiana", "Amritsar", "Jaipur"
    ]

    brands = [
        "Brand A", "Brand B", "Brand C",
        "Brand D", "Brand E"
    ]

    units = rng.integers(1, 15, n)
    selling_price = rng.integers(40, 500, n)
    cost_price = selling_price * rng.uniform(0.55, 0.82, n)

    df = pd.DataFrame({
        "Invoice_ID": [
            f"INV{v:05d}"
            for v in rng.integers(1, 901, n)
        ],
        "Invoice_Date": dates,
        "City": rng.choice(cities, n),
        "Category": rng.choice(categories, n),
        "Brand": rng.choice(brands, n),
        "Channel": rng.choice(
            ["Retail", "Online", "Wholesale"], n
        ),
        "Units": units,
        "Selling_Price": selling_price,
        "Cost_Price": cost_price.round(2)
    })

    df["Revenue"] = (
        df["Units"] * df["Selling_Price"]
    ).round(2)

    df["Cost"] = (
        df["Units"] * df["Cost_Price"]
    ).round(2)

    df["Margin"] = (
        df["Revenue"] - df["Cost"]
    ).round(2)

    df["Month_Name"] = df["Invoice_Date"].dt.strftime("%b")
    df["Year"] = df["Invoice_Date"].dt.year

    return df


# =====================================================
# DATA PROCESSING
# =====================================================

def read_uploaded_file(file):

    if file.name.lower().endswith(".csv"):
        try:
            return pd.read_csv(file)
        except UnicodeDecodeError:
            file.seek(0)
            return pd.read_csv(file, encoding="latin1")

    return pd.read_excel(file)


def standardize_fmcg(df):

    df = df.copy()

    df.columns = [
        str(c).strip().replace(" ", "_").lower()
        for c in df.columns
    ]

    aliases = {
        "invoice_id": [
            "invoice_id", "invoice", "bill_no", "transaction_id"
        ],
        "invoice_date": [
            "invoice_date", "date", "order_date", "sales_date"
        ],
        "category": [
            "category", "product_category", "product_type"
        ],
        "city": [
            "city", "location"
        ],
        "channel": [
            "channel", "sales_channel"
        ],
        "units": [
            "units", "quantity", "qty", "units_sold"
        ],
        "revenue": [
            "revenue", "sales", "total_sales", "total_revenue"
        ],
        "selling_price": [
            "selling_price", "sale_price", "unit_price"
        ],
        "cost_price": [
            "cost_price", "purchase_price"
        ],
        "profit": [
            "margin", "profit", "total_profit"
        ],
        "brand": [
            "brand", "product_brand"
        ]
    }

    rename = {}

    for standard, options in aliases.items():
        for option in options:
            if option in df.columns:
                rename[option] = standard
                break

    df = df.rename(columns=rename)

    if "units" not in df.columns:
        df["units"] = 1

    df["units"] = pd.to_numeric(
        df["units"], errors="coerce"
    ).fillna(0)

    if "revenue" not in df.columns:
        if "selling_price" in df.columns:
            df["revenue"] = (
                df["units"] *
                pd.to_numeric(df["selling_price"], errors="coerce").fillna(0)
            )
        else:
            df["revenue"] = 0

    df["revenue"] = pd.to_numeric(
        df["revenue"], errors="coerce"
    ).fillna(0)

    if "profit" not in df.columns:
        if "cost_price" in df.columns:
            cost = (
                df["units"] *
                pd.to_numeric(df["cost_price"], errors="coerce").fillna(0)
            )
            df["profit"] = df["revenue"] - cost
        else:
            df["profit"] = 0

    df["profit"] = pd.to_numeric(
        df["profit"], errors="coerce"
    ).fillna(0)

    if "invoice_id" not in df.columns:
        df["invoice_id"] = [
            f"ROW{i}" for i in range(len(df))
        ]

    if "invoice_date" in df.columns:
        df["invoice_date"] = pd.to_datetime(
            df["invoice_date"], errors="coerce"
        )

    for col in ["category", "city", "channel", "brand"]:
        if col not in df.columns:
            df[col] = "Not Available"

        df[col] = df[col].fillna("Not Available").astype(str)

    return df


def format_money(value):
    return f"₹{value:,.2f}"


# =====================================================
# PROJECT FILE DISCOVERY
# =====================================================

APP_FOLDER = Path(__file__).resolve().parent
ROOT_FOLDER = APP_FOLDER.parent

def find_project_files(extension):

    found = []

    for folder in [ROOT_FOLDER, APP_FOLDER]:
        if folder.exists():
            for path in folder.rglob(f"*{extension}"):
                if ".git" not in path.parts:
                    found.append(path)

    unique = list(dict.fromkeys(found))

    return unique


# Look for an actual FMCG dataset in the repository
def find_fmcg_csv():

    candidates = find_project_files(".csv")

    for path in candidates:
        name = path.name.lower()

        if "fmcg" in name or "cleaned" in name or "sales" in name:
            try:
                if path.stat().st_size > 100:
                    df = pd.read_csv(path, nrows=5)
                    cols = [
                        c.lower().replace(" ", "_")
                        for c in df.columns
                    ]

                    if (
                        "revenue" in cols
                        or "selling_price" in cols
                        or "sales" in cols
                    ):
                        return path
            except Exception:
                continue

    return None


# =====================================================
# HEADER
# =====================================================

st.markdown("""
<div class="hero">
    <h1>📊 InsightIQ</h1>
    <p>Interactive Business Intelligence & Data Analytics Platform</p>
    <p>Explore data. Discover patterns. Make better decisions.</p>
</div>
""", unsafe_allow_html=True)


# =====================================================
# NAVIGATION
# =====================================================

st.sidebar.title("📊 INSIGHTIQ")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Home",
        "Dynamic Analytics",
        "Power BI Dashboard"
    ]
)

st.sidebar.markdown("---")
st.sidebar.caption("Business Intelligence Platform")
st.sidebar.caption("Python | Analytics | Visualization")


# =====================================================
# HOME DASHBOARD
# =====================================================

if page == "Home":

    st.title("Welcome to InsightIQ")

    st.write(
        "InsightIQ is a data analytics platform that helps users "
        "upload datasets, explore information, identify data-quality "
        "issues and create interactive visualizations."
    )

    st.markdown("### Explore the Platform")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="info-card">
            <h3>📁 Dynamic Analytics</h3>
            <p>Upload your own CSV or Excel dataset and explore
            it through statistical summaries, visualizations
            and data-cleaning tools.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="info-card">
            <h3>📈 Power BI Dashboard</h3>
            <p>Explore FMCG business performance through
            revenue trends, category analysis, sales
            distribution and business KPIs.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("### Key Capabilities")

    a, b, c = st.columns(3)

    a.metric("Analytics Tools", "6+")
    b.metric("File Formats", "CSV / XLSX / XLS")
    c.metric("Visualization", "Interactive")

    st.markdown("### Technology Stack")

    st.write(
        "Python, Streamlit, Pandas, NumPy, Plotly, "
        "Power BI, DAX, Power Query, GitHub"
    )

    st.info(
        "Start with Dynamic Analytics to upload your own dataset "
        "or explore the built-in sample dataset."
    )


# =====================================================
# DYNAMIC ANALYTICS
# =====================================================

elif page == "Dynamic Analytics":

    st.title("📊 Dynamic Data Analytics")

    st.write(
        "Upload your dataset or explore the built-in FMCG sample dataset."
    )

    data_source = st.radio(
        "Choose your data source",
        [
            "Use Sample Dataset",
            "Upload My Own Dataset"
        ],
        horizontal=True
    )

    df = None

    if data_source == "Use Sample Dataset":

        df = create_sample_data()

        st.success(
            "Sample FMCG dataset loaded successfully! "
            "This is demonstration data."
        )

        st.download_button(
            "⬇️ Download Sample Dataset",
            data=df.to_csv(index=False).encode("utf-8"),
            file_name="InsightIQ_Sample_FMCG.csv",
            mime="text/csv"
        )

    else:

        uploaded_file = st.file_uploader(
            "Choose your CSV or Excel file",
            type=["csv", "xlsx", "xls"],
            help="Upload a dataset to begin analysis."
        )

        if uploaded_file is not None:
            try:
                df = read_uploaded_file(uploaded_file)

                if df.empty:
                    st.error("The uploaded dataset is empty.")
                    df = None
                else:
                    st.success("Your dataset was uploaded successfully!")

            except Exception as e:
                st.error(f"Could not read the uploaded file: {e}")

    if df is not None:

        st.markdown("---")
        st.markdown("### Dataset Overview")

        c1, c2, c3, c4 = st.columns(4)

        c1.metric("Total Rows", f"{len(df):,}")
        c2.metric("Total Columns", f"{len(df.columns):,}")
        c3.metric(
            "Missing Values",
            f"{int(df.isnull().sum().sum()):,}"
        )
        c4.metric(
            "Duplicate Rows",
            f"{int(df.duplicated().sum()):,}"
        )

        tab1, tab2, tab3, tab4 = st.tabs([
            "📋 Data Preview",
            "📊 Statistics",
            "📈 Visualizations",
            "🧹 Data Cleaning"
        ])

        # DATA PREVIEW
        with tab1:

            st.subheader("Dataset Preview")

            st.dataframe(
                df.head(100),
                use_container_width=True
            )

            st.subheader("Column Information")

            info = pd.DataFrame({
                "Column": df.columns,
                "Data Type": df.dtypes.astype(str).values,
                "Missing Values": df.isnull().sum().values,
                "Unique Values": df.nunique().values
            })

            st.dataframe(info, use_container_width=True)

        # STATISTICS
        with tab2:

            st.subheader("Statistical Summary")

            st.dataframe(
                df.describe(include="all").T,
                use_container_width=True
            )

            st.subheader("Missing Values Analysis")

            missing = df.isnull().sum().reset_index()
            missing.columns = ["Column", "Missing Values"]

            missing = missing[missing["Missing Values"] > 0]

            if not missing.empty:
                st.dataframe(missing, use_container_width=True)
            else:
                st.success("No missing values found.")

        # VISUALIZATIONS
        with tab3:

            st.subheader("Interactive Visualizations")

            chart_type = st.selectbox(
                "Select Chart Type",
                [
                    "Bar Chart",
                    "Line Chart",
                    "Pie Chart",
                    "Histogram",
                    "Scatter Plot",
                    "Box Plot"
                ]
            )

            all_cols = df.columns.tolist()

            numeric_cols = df.select_dtypes(
                include=np.number
            ).columns.tolist()

            if chart_type == "Histogram":

                if numeric_cols:
                    col = st.selectbox(
                        "Select Numeric Column",
                        numeric_cols
                    )

                    fig = px.histogram(
                        df,
                        x=col,
                        title=f"Distribution of {col}",
                        template="plotly_white",
                        color_discrete_sequence=["#087F8C"]
                    )

                    st.plotly_chart(
                        fig, use_container_width=True
                    )
                else:
                    st.warning("No numeric columns found.")

            elif chart_type == "Pie Chart":

                col = st.selectbox(
                    "Select Category Column",
                    all_cols
                )

                pie_df = (
                    df[col].astype(str)
                    .value_counts()
                    .head(15)
                    .reset_index()
                )

                pie_df.columns = ["Category", "Count"]

                fig = px.pie(
                    pie_df,
                    names="Category",
                    values="Count",
                    title=f"Distribution of {col}",
                    template="plotly_white"
                )

                st.plotly_chart(
                    fig, use_container_width=True
                )

            elif chart_type in ["Bar Chart", "Line Chart"]:

                x_col = st.selectbox(
                    "Select X Axis",
                    all_cols
                )

                y_options = [
                    c for c in numeric_cols if c != x_col
                ]

                if y_options:

                    y_col = st.selectbox(
                        "Select Y Axis",
                        y_options
                    )

                    if chart_type == "Bar Chart":
                        fig = px.bar(
                            df,
                            x=x_col,
                            y=y_col,
                            title=f"{y_col} by {x_col}",
                            template="plotly_white",
                            color_discrete_sequence=["#176B87"]
                        )
                    else:
                        fig = px.line(
                            df,
                            x=x_col,
                            y=y_col,
                            title=f"{y_col} by {x_col}",
                            template="plotly_white",
                            markers=True
                        )

                    st.plotly_chart(
                        fig, use_container_width=True
                    )
                else:
                    st.warning("A numeric Y-axis column is required.")

            elif chart_type == "Scatter Plot":

                if len(numeric_cols) >= 2:

                    x_col = st.selectbox(
                        "X Axis",
                        numeric_cols
                    )

                    y_options = [
                        c for c in numeric_cols if c != x_col
                    ]

                    y_col = st.selectbox(
                        "Y Axis",
                        y_options
                    )

                    fig = px.scatter(
                        df,
                        x=x_col,
                        y=y_col,
                        template="plotly_white",
                        title=f"{x_col} vs {y_col}"
                    )

                    st.plotly_chart(
                        fig, use_container_width=True
                    )
                else:
                    st.warning("At least two numeric columns are required.")

            elif chart_type == "Box Plot":

                if numeric_cols:

                    col = st.selectbox(
                        "Select Numeric Column",
                        numeric_cols
                    )

                    fig = px.box(
                        df,
                        y=col,
                        template="plotly_white",
                        title=f"Box Plot of {col}"
                    )

                    st.plotly_chart(
                        fig, use_container_width=True
                    )
                else:
                    st.warning("No numeric columns found.")

        # DATA CLEANING
        with tab4:

            st.subheader("Data Quality and Cleaning")

            st.write(
                "Select the cleaning operations you want to perform."
            )

            cleaned_df = df.copy()

            remove_duplicates = st.checkbox(
                "Remove Duplicate Rows",
                value=False
            )

            fill_missing = st.checkbox(
                "Fill Missing Numeric Values with Median",
                value=False
            )

            if remove_duplicates:
                cleaned_df = cleaned_df.drop_duplicates()

            if fill_missing:

                numeric_columns = cleaned_df.select_dtypes(
                    include=np.number
                ).columns

                for col in numeric_columns:

                    if cleaned_df[col].isnull().any():
                        median_value = cleaned_df[col].median()

                        cleaned_df[col] = cleaned_df[col].fillna(
                            median_value
                        )

            st.metric(
                "Rows After Cleaning",
                f"{len(cleaned_df):,}"
            )

            st.metric(
                "Remaining Missing Values",
                f"{int(cleaned_df.isnull().sum().sum()):,}"
            )

            st.dataframe(
                cleaned_df.head(50),
                use_container_width=True
            )

            st.download_button(
                "⬇️ Download Cleaned Dataset",
                data=cleaned_df.to_csv(index=False).encode("utf-8"),
                file_name="InsightIQ_Cleaned_Data.csv",
                mime="text/csv"
            )


# =====================================================
# POWER BI DASHBOARD
# =====================================================

elif page == "Power BI Dashboard":

    st.title("📈 FMCG Business Intelligence Dashboard")

    st.write(
        "Explore sales performance, revenue trends, "
        "category contribution and business KPIs."
    )

    # Find actual dataset
    fmcg_path = find_fmcg_csv()

    if fmcg_path:

        try:
            raw_df = pd.read_csv(fmcg_path)
            sales_df = standardize_fmcg(raw_df)

            data_label = f"Project dataset: {fmcg_path.name}"

        except Exception:
            sales_df = create_sample_data()
            sales_df = standardize_fmcg(sales_df)
            data_label = "Built-in demonstration dataset"

    else:

        sales_df = standardize_fmcg(
            create_sample_data()
        )

        data_label = "Built-in demonstration dataset"

    st.caption(f"Data source: {data_label}")

    if "demonstration" in data_label.lower():
        st.info(
            "Demo data is being used because a matching FMCG CSV "
            "was not found in the repository. Add your actual cleaned "
            "FMCG CSV to the repository to display its figures here."
        )

    # KPI CALCULATIONS
    total_revenue = sales_df["revenue"].sum()
    total_transactions = sales_df["invoice_id"].nunique()
    total_units = sales_df["units"].sum()
    total_profit = sales_df["profit"].sum()

    st.markdown("### Key Performance Indicators")

    k1, k2, k3, k4 = st.columns(4)

    k1.metric(
        "Total Revenue",
        format_money(total_revenue)
    )

    k2.metric(
        "Total Transactions",
        f"{total_transactions:,}"
    )

    k3.metric(
        "Total Units Sold",
        f"{total_units:,.0f}"
    )

    k4.metric(
        "Total Profit",
        format_money(total_profit)
    )

    st.markdown("---")
    st.markdown("### Sales Performance Analysis")

    # MONTHLY REVENUE
    col1, col2 = st.columns(2)

    with col1:

        st.markdown("#### Monthly Revenue Trend")

        monthly_df = sales_df.copy()

        if (
            "invoice_date" in monthly_df.columns
            and monthly_df["invoice_date"].notna().any()
        ):

            monthly_df = monthly_df.dropna(
                subset=["invoice_date"]
            )

            monthly_df["Month"] = (
                monthly_df["invoice_date"].dt.to_period("M").astype(str)
            )

            monthly = (
                monthly_df.groupby("Month", as_index=False)["revenue"]
                .sum()
                .sort_values("Month")
            )

        else:

            monthly = (
                monthly_df.groupby("category", as_index=False)["revenue"]
                .sum()
                .rename(columns={"category": "Month"})
            )

        fig1 = px.line(
            monthly,
            x="Month",
            y="revenue",
            markers=True,
            title="Revenue Trend",
            template="plotly_white",
            color_discrete_sequence=["#087F8C"]
        )

        fig1.update_layout(
            xaxis_title="Month",
            yaxis_title="Revenue",
            hovermode="x unified"
        )

        st.plotly_chart(
            fig1, use_container_width=True
        )

    # CATEGORY REVENUE
    with col2:

        st.markdown("#### Revenue by Category")

        category_df = (
            sales_df.groupby("category", as_index=False)["revenue"]
            .sum()
            .sort_values("revenue", ascending=False)
        )

        fig2 = px.bar(
            category_df,
            x="category",
            y="revenue",
            title="Category-wise Revenue",
            template="plotly_white",
            color="revenue",
            color_continuous_scale="Teal"
        )

        fig2.update_layout(
            xaxis_title="Category",
            yaxis_title="Revenue",
            coloraxis_showscale=False
        )

        st.plotly_chart(
            fig2, use_container_width=True
        )

    # CHANNEL AND CITY ANALYSIS
    col3, col4 = st.columns(2)

    with col3:

        st.markdown("#### Sales Channel Distribution")

        channel_df = (
            sales_df.groupby("channel", as_index=False)["revenue"]
            .sum()
        )

        fig3 = px.pie(
            channel_df,
            names="channel",
            values="revenue",
            hole=0.45,
            title="Revenue by Sales Channel",
            template="plotly_white"
        )

        st.plotly_chart(
            fig3, use_container_width=True
        )

    with col4:

        st.markdown("#### City-wise Revenue")

        city_df = (
            sales_df.groupby("city", as_index=False)["revenue"]
            .sum()
            .sort_values("revenue", ascending=False)
            .head(10)
        )

        fig4 = px.bar(
            city_df,
            x="revenue",
            y="city",
            orientation="h",
            title="Top Cities by Revenue",
            template="plotly_white",
            color_discrete_sequence=["#176B87"]
        )

        fig4.update_layout(
            yaxis={"categoryorder": "total ascending"}
        )

        st.plotly_chart(
            fig4, use_container_width=True
        )

    # DATA TABLE
    st.markdown("---")
    st.markdown("### Category Performance Summary")

    summary = (
        sales_df.groupby("category")
        .agg(
            Total_Revenue=("revenue", "sum"),
            Total_Units=("units", "sum"),
            Total_Profit=("profit", "sum"),
            Transactions=("invoice_id", "nunique")
        )
        .reset_index()
    )

    st.dataframe(
        summary,
        use_container_width=True
    )

    # PROJECT FILES
    st.markdown("---")
    st.markdown("### Power BI Project Files")

    st.write(
        "Download the original Power BI report and PDF documentation."
    )

    all_files = find_project_files(".pdf") + find_project_files(".pbix")

    pdf_files = [
        p for p in all_files if p.suffix.lower() == ".pdf"
    ]

    pbix_files = [
        p for p in all_files if p.suffix.lower() == ".pbix"
    ]

    download_col1, download_col2 = st.columns(2)

    with download_col1:

        st.markdown("#### PDF Report")

        if pdf_files:

            for i, pdf in enumerate(pdf_files):

                st.download_button(
                    f"⬇️ Download {pdf.name}",
                    data=pdf.read_bytes(),
                    file_name=pdf.name,
                    mime="application/pdf",
                    key=f"pdf_{i}"
                )

        else:
            st.warning(
                "PDF report not found. Add the PDF to the PowerBI folder."
            )

    with download_col2:

        st.markdown("#### Power BI File")

        if pbix_files:

            for i, pbix in enumerate(pbix_files):

                st.download_button(
                    f"⬇️ Download {pbix.name}",
                    data=pbix.read_bytes(),
                    file_name=pbix.name,
                    mime="application/octet-stream",
                    key=f"pbix_{i}"
                )

        else:
            st.warning(
                "PBIX file not found. Add the PBIX to the PowerBI folder."
            )

    st.caption(
        "Interactive charts are generated in this web application "
        "from the available FMCG dataset. The original PBIX file "
        "is available separately for download."
    )


# =====================================================
# FOOTER
# =====================================================

st.markdown("---")

st.markdown(
    "<p style='text-align:center;color:#52657C;'>"
    "InsightIQ | Turning Data into Decisions"
    "</p>",
    unsafe_allow_html=True
)
