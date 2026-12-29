
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# -------------------------------------------------
# PAGE CONFIGURATION
# -------------------------------------------------
st.set_page_config(
    page_title="InsightIQ | Data Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------------------------------------
# PROFESSIONAL UI
# -------------------------------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #F4F7FC;
    color: #172B4D;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #101D35 0%, #172D50 100%);
}

[data-testid="stSidebar"] * {
    color: #F4F7FC !important;
}

.hero {
    background: linear-gradient(115deg, #101D35, #244D7C, #176E83);
    padding: 32px 36px;
    border-radius: 18px;
    color: white;
    margin-bottom: 24px;
}

.hero h1 {
    color: white;
    font-size: 36px;
    font-weight: 800;
    margin: 0;
}

.hero p {
    color: #D9E7F7;
    margin-top: 8px;
    font-size: 14px;
}

.section-title {
    font-size: 21px;
    font-weight: 750;
    color: #172B4D;
    margin: 14px 0;
}

.metric-card {
    background: white;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #E4EAF2;
    box-shadow: 0 3px 12px rgba(20, 43, 77, 0.04);
    min-height: 105px;
}

.metric-label {
    color: #718096;
    font-size: 12px;
    font-weight: 600;
    text-transform: uppercase;
}

.metric-value {
    color: #172B4D;
    font-size: 27px;
    font-weight: 800;
    margin-top: 8px;
}

.panel {
    background: white;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #E4EAF2;
}

.stButton > button,
.stDownloadButton > button {
    background: #2463A5;
    color: white;
    border: none;
    border-radius: 9px;
    font-weight: 600;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    background: #174A7E;
    color: white;
}

div[data-testid="stTabs"] button {
    font-weight: 600;
}

footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# -------------------------------------------------
# SIDEBAR
# -------------------------------------------------
with st.sidebar:
    st.markdown("## 📊 InsightIQ")
    st.caption("YOUR DATA. YOUR INSIGHTS.")
    st.markdown("---")

    st.markdown("### 📁 Upload Dataset")

    uploaded_file = st.file_uploader(
        "Choose a CSV or Excel file",
        type=["csv", "xlsx"]
    )

    st.markdown("---")
    st.markdown("### ⚙️ Data Cleaning")

    remove_duplicates = st.checkbox("Remove duplicate rows")
    fill_missing = st.checkbox(
        "Fill missing numeric values with median"
    )

    st.markdown("---")
    st.caption("InsightIQ Analytics Platform")
    st.caption("Built with Python & Streamlit")

# -------------------------------------------------
# HERO SECTION
# -------------------------------------------------
st.markdown("""
<div class="hero">
    <h1>InsightIQ</h1>
    <p>Transform raw data into meaningful insights.
    Explore, analyse and visualise your data in one place.</p>
</div>
""", unsafe_allow_html=True)

# -------------------------------------------------
# EMPTY STATE
# -------------------------------------------------
if uploaded_file is None:
    st.markdown("## Welcome to your analytics workspace")

    st.write(
        "Upload your dataset to automatically generate "
        "an overview, statistical summaries and interactive visualisations."
    )

    a, b, c = st.columns(3)

    with a:
        st.markdown("""
        <div class="metric-card">
        <h2>📂</h2>
        <b>Upload Data</b>
        <p>Import CSV and Excel datasets.</p>
        </div>
        """, unsafe_allow_html=True)

    with b:
        st.markdown("""
        <div class="metric-card">
        <h2>📈</h2>
        <b>Explore Insights</b>
        <p>Discover patterns through interactive charts.</p>
        </div>
        """, unsafe_allow_html=True)

    with c:
        st.markdown("""
        <div class="metric-card">
        <h2>🧹</h2>
        <b>Improve Data Quality</b>
        <p>Identify missing values and duplicates.</p>
        </div>
        """, unsafe_allow_html=True)

    st.info("👈 Upload a dataset using the sidebar to get started.")
    st.stop()

# -------------------------------------------------
# READ FILE
# -------------------------------------------------
try:
    uploaded_file.seek(0)

    if uploaded_file.name.lower().endswith(".csv"):
        try:
            df = pd.read_csv(uploaded_file)
        except UnicodeDecodeError:
            uploaded_file.seek(0)
            df = pd.read_csv(uploaded_file, encoding="latin-1")
    else:
        df = pd.read_excel(uploaded_file)

except Exception as e:
    st.error(f"Unable to read the uploaded file: {e}")
    st.stop()

if df.empty or len(df.columns) == 0:
    st.error("Your dataset is empty.")
    st.stop()

data = df.copy()

# -------------------------------------------------
# DATE DETECTION
# -------------------------------------------------
for col in data.columns:
    if (
        data[col].dtype == "object"
        and any(x in str(col).lower()
                for x in ["date", "time", "timestamp"])
    ):
        parsed = pd.to_datetime(data[col], errors="coerce")
        if parsed.notna().sum() > 0:
            data[col] = parsed

# -------------------------------------------------
# CLEANING
# -------------------------------------------------
if remove_duplicates:
    data = data.drop_duplicates()

if fill_missing:
    for col in data.select_dtypes(include="number").columns:
        if data[col].notna().any():
            data[col] = data[col].fillna(data[col].median())

numeric_cols = data.select_dtypes(include="number").columns.tolist()
date_cols = data.select_dtypes(include=["datetime", "datetimetz"]).columns.tolist()
categorical_cols = data.select_dtypes(
    include=["object", "category", "bool"]
).columns.tolist()

# -------------------------------------------------
# DATASET HEADER
# -------------------------------------------------
st.markdown(
    f"### 📁 {uploaded_file.name}"
)

st.caption(
    f"Dataset loaded successfully • "
    f"{len(data):,} rows • {len(data.columns)} columns"
)

# -------------------------------------------------
# KPI CARDS
# -------------------------------------------------
missing = int(data.isna().sum().sum())
duplicates = int(data.duplicated().sum())

k1, k2, k3, k4 = st.columns(4)

metrics = [
    ("TOTAL ROWS", f"{len(data):,}"),
    ("TOTAL COLUMNS", f"{len(data.columns):,}"),
    ("MISSING CELLS", f"{missing:,}"),
    ("DUPLICATE ROWS", f"{duplicates:,}")
]

for col, (label, value) in zip([k1, k2, k3, k4], metrics):
    with col:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
        </div>
        """, unsafe_allow_html=True)

st.markdown("---")

# -------------------------------------------------
# TABS
# -------------------------------------------------
tab1, tab2, tab3, tab4 = st.tabs([
    "🏠 Overview",
    "📊 Visualise",
    "🧹 Data Quality",
    "📋 Data Explorer"
])

# -------------------------------------------------
# OVERVIEW
# -------------------------------------------------
with tab1:
    st.markdown('<div class="section-title">Dataset Overview</div>',
                unsafe_allow_html=True)

    left, right = st.columns([1.5, 1])

    with left:
        st.markdown("#### Column Information")

        info = pd.DataFrame({
            "Column": data.columns,
            "Type": [str(data[c].dtype) for c in data.columns],
            "Unique Values": [data[c].nunique() for c in data.columns],
            "Missing": [data[c].isna().sum() for c in data.columns]
        })

        st.dataframe(
            info,
            use_container_width=True,
            hide_index=True
        )

    with right:
        st.markdown("#### Column Type Distribution")

        type_data = pd.DataFrame({
            "Type": ["Numeric", "Categorical", "Date"],
            "Count": [
                len(numeric_cols),
                len(categorical_cols),
                len(date_cols)
            ]
        })

        fig = px.pie(
            type_data,
            names="Type",
            values="Count",
            hole=0.58
        )

        fig.update_layout(
            margin=dict(t=10, b=10, l=5, r=5),
            height=280,
            legend_title=""
        )

        st.plotly_chart(fig, use_container_width=True)

    st.markdown("#### Statistical Summary")

    if numeric_cols:
        st.dataframe(
            data[numeric_cols].describe().T,
            use_container_width=True
        )
    else:
        st.info("No numeric columns detected.")

# -------------------------------------------------
# VISUALISATION
# -------------------------------------------------
with tab2:
    st.markdown('<div class="section-title">Build Your Visualisation</div>',
                unsafe_allow_html=True)

    st.caption("Select your own columns to create interactive charts.")

    chart_type = st.selectbox(
        "Choose visualisation",
        ["Bar Chart", "Line Chart", "Histogram",
         "Box Plot", "Scatter Plot", "Pie Chart"]
    )

    if chart_type == "Histogram" or chart_type == "Box Plot":
        if numeric_cols:
            x = st.selectbox("Select numeric column", numeric_cols)

            if chart_type == "Histogram":
                fig = px.histogram(
                    data, x=x, title=f"Distribution of {x}",
                    color_discrete_sequence=["#2878B5"]
                )
            else:
                fig = px.box(
                    data, y=x, title=f"Box Plot of {x}",
                    color_discrete_sequence=["#159B89"]
                )

            st.plotly_chart(fig, use_container_width=True)
        else:
            st.warning("No numeric columns are available.")

    elif chart_type == "Scatter Plot":
        if len(numeric_cols) >= 2:
            x = st.selectbox("X-axis", numeric_cols, key="scatterx")
            y = st.selectbox("Y-axis", numeric_cols, key="scattery")

            fig = px.scatter(
                data, x=x, y=y,
                title=f"{y} vs {x}",
                color_discrete_sequence=["#2878B5"]
            )

            st.plotly_chart(fig, use_container_width=True)
        else:
            st.warning("At least two numeric columns are required.")

    elif chart_type == "Pie Chart":
        possible = categorical_cols + numeric_cols

        if possible and numeric_cols:
            names = st.selectbox("Category column", possible)
            values = st.selectbox("Values column", numeric_cols)

            grouped = data.groupby(names, dropna=False)[values].sum().reset_index()

            fig = px.pie(
                grouped, names=names, values=values,
                title=f"{values} by {names}", hole=0.4
            )

            st.plotly_chart(fig, use_container_width=True)
        else:
            st.warning("Pie chart needs a category and numeric column.")

    else:
        possible_x = categorical_cols + date_cols + numeric_cols

        if possible_x and numeric_cols:
            x = st.selectbox("X-axis", possible_x)
            y = st.selectbox("Y-axis", numeric_cols)

            if chart_type == "Bar Chart":
                fig = px.bar(
                    data, x=x, y=y,
                    title=f"{y} by {x}",
                    color_discrete_sequence=["#2878B5"]
                )
            else:
                fig = px.line(
                    data, x=x, y=y,
                    title=f"{y} over {x}",
                    markers=True,
                    color_discrete_sequence=["#159B89"]
                )

            st.plotly_chart(fig, use_container_width=True)
        else:
            st.warning("No suitable columns found for this chart.")

# -------------------------------------------------
# DATA QUALITY
# -------------------------------------------------
with tab3:
    st.markdown('<div class="section-title">Data Quality Report</div>',
                unsafe_allow_html=True)

    quality = pd.DataFrame({
        "Column": data.columns,
        "Missing Values": data.isna().sum().values,
        "Missing Percentage": (
            data.isna().mean().values * 100
        ).round(2),
        "Unique Values": data.nunique().values
    })

    st.dataframe(
        quality,
        use_container_width=True,
        hide_index=True
    )

    if missing == 0 and duplicates == 0:
        st.success("No missing cells or duplicate rows detected.")
    else:
        st.warning(
            f"Found {missing:,} missing cells and "
            f"{duplicates:,} duplicate rows."
        )

# -------------------------------------------------
# DATA EXPLORER
# -------------------------------------------------
with tab4:
    st.markdown('<div class="section-title">Explore Your Data</div>',
                unsafe_allow_html=True)

    st.dataframe(
        data.head(500),
        use_container_width=True,
        height=420
    )

    st.markdown("#### Download Processed Dataset")

    csv = data.to_csv(index=False).encode("utf-8")

    st.download_button(
        "⬇️ Download Cleaned CSV",
        data=csv,
        file_name="InsightIQ_Processed_Data.csv",
        mime="text/csv"
    )

# -------------------------------------------------
# FOOTER
# -------------------------------------------------
st.markdown("---")

st.markdown(
    "<center style='color:#718096;'>"
    "InsightIQ | Transforming Data into Insights"
    "</center>",
    unsafe_allow_html=True
)
