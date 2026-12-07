import io
from datetime import datetime

import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="Smart Data Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------- Styling ----------
st.markdown("""
<style>
    .main {background-color: #f7f9fc;}
    [data-testid="stMetric"] {
        background: white; padding: 16px; border-radius: 12px;
        border: 1px solid #e7ebf2;
    }
    .block-container {padding-top: 1.8rem; padding-bottom: 2rem;}
    h1, h2, h3 {color: #15243a;}
</style>
""", unsafe_allow_html=True)

st.title("📊 Smart Data Analytics Dashboard")
st.caption("Upload, explore, visualize, clean, and understand your data — all in one place.")

# ---------- Helpers ----------
@st.cache_data
def load_file(file_bytes: bytes, filename: str) -> pd.DataFrame:
    buffer = io.BytesIO(file_bytes)
    if filename.lower().endswith(".csv"):
        return pd.read_csv(buffer)
    if filename.lower().endswith((".xlsx", ".xls")):
        return pd.read_excel(buffer)
    raise ValueError("Unsupported file format. Please upload CSV or Excel.")

def make_csv_download(dataframe: pd.DataFrame) -> bytes:
    return dataframe.to_csv(index=False).encode("utf-8")

def make_text_report(dataframe: pd.DataFrame) -> str:
    numeric = dataframe.select_dtypes(include=np.number)
    lines = [
        "SMART DATA ANALYTICS REPORT",
        f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        "",
        f"Rows: {dataframe.shape[0]}",
        f"Columns: {dataframe.shape[1]}",
        f"Missing cells: {int(dataframe.isna().sum().sum())}",
        "",
        "COLUMN DATA TYPES",
        dataframe.dtypes.astype(str).to_string(),
        "",
        "DESCRIPTIVE STATISTICS",
        numeric.describe().round(3).to_string() if not numeric.empty else "No numeric columns found.",
    ]
    return "\n".join(lines)

# ---------- Sidebar ----------
st.sidebar.header("⚙️ Dashboard settings")
uploaded_file = st.sidebar.file_uploader(
    "Upload your dataset",
    type=["csv", "xlsx", "xls"],
    help="Supported formats: CSV and Excel.",
)
use_sample = st.sidebar.checkbox("Use included sample sales dataset", value=uploaded_file is None)

# ---------- Load data ----------
data = None
source_name = ""

if uploaded_file is not None:
    try:
        data = load_file(uploaded_file.getvalue(), uploaded_file.name)
        source_name = uploaded_file.name
    except Exception as exc:
        st.error(f"Could not read this file: {exc}")
        st.stop()
elif use_sample:
    sample_path = Path(__file__).parent / "sample_sales_data.csv"
    data = pd.read_csv(sample_path)
    source_name = "sample_sales_data.csv"

if data is None:
    st.info("Upload a CSV or Excel file in the sidebar, or select the sample dataset to explore the app.")
    st.stop()

if data.empty:
    st.warning("The selected dataset has no rows. Please upload a dataset containing data.")
    st.stop()

# Avoid modifying original source data
original_data = data.copy()
st.success(f"Dataset loaded: **{source_name}**")

# ---------- Navigation ----------
tab_overview, tab_explore, tab_visualize, tab_clean, tab_report = st.tabs(
    ["🏠 Overview", "🔎 Explore data", "📈 Visualizations", "🧹 Data cleaning", "📄 Report"]
)

with tab_overview:
    st.subheader("Dataset overview")
    total_rows, total_columns = data.shape
    missing_cells = int(data.isna().sum().sum())
    duplicate_rows = int(data.duplicated().sum())
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total records", f"{total_rows:,}")
    c2.metric("Total columns", f"{total_columns:,}")
    c3.metric("Missing cells", f"{missing_cells:,}")
    c4.metric("Duplicate rows", f"{duplicate_rows:,}")

    left, right = st.columns([1.3, 1])
    with left:
        st.markdown("#### Data preview")
        st.dataframe(data.head(10), use_container_width=True)
    with right:
        st.markdown("#### Column information")
        info_df = pd.DataFrame({
            "Column": data.columns.astype(str),
            "Data type": data.dtypes.astype(str).values,
            "Missing": data.isna().sum().values,
            "Unique values": data.nunique(dropna=True).values,
        })
        st.dataframe(info_df, use_container_width=True, hide_index=True)

    numeric_data = data.select_dtypes(include=np.number)
    if not numeric_data.empty:
        st.markdown("#### Numeric summary")
        st.dataframe(numeric_data.describe().T.round(2), use_container_width=True)

with tab_explore:
    st.subheader("Explore your dataset")
    search_text = st.text_input("Search for a value across the dataset")
    filtered = data.copy()
    if search_text:
        mask = filtered.astype(str).apply(
            lambda column: column.str.contains(search_text, case=False, na=False)
        ).any(axis=1)
        filtered = filtered[mask]
    st.caption(f"Showing {len(filtered):,} of {len(data):,} records")
    st.dataframe(filtered, use_container_width=True, height=380)

    selected_column = st.selectbox("Choose a column for frequency analysis", data.columns)
    frequency = data[selected_column].fillna("(Missing)").astype(str).value_counts().head(20)
    freq_df = frequency.rename_axis(str(selected_column)).reset_index(name="Count")
    st.plotly_chart(
        px.bar(freq_df, x=str(selected_column), y="Count",
               title=f"Top values in {selected_column}", text_auto=True),
        use_container_width=True
    )

with tab_visualize:
    st.subheader("Create interactive visualizations")
    numeric_columns = data.select_dtypes(include=np.number).columns.tolist()
    all_columns = data.columns.tolist()

    if not numeric_columns:
        st.warning("No numeric columns were detected. Add numeric data to create numerical charts.")
    else:
        chart_type = st.selectbox("Chart type", ["Bar chart", "Line chart", "Scatter plot", "Histogram", "Box plot"])
        if chart_type in ["Bar chart", "Line chart"]:
            x_col = st.selectbox("X-axis column", all_columns, key="bar_x")
            y_col = st.selectbox("Y-axis numeric column", numeric_columns, key="bar_y")
            plot_df = data[[x_col, y_col]].dropna()
            if chart_type == "Bar chart":
                fig = px.bar(plot_df, x=x_col, y=y_col, color=x_col, title=f"{y_col} by {x_col}")
            else:
                fig = px.line(plot_df, x=x_col, y=y_col, markers=True, title=f"{y_col} over {x_col}")
        elif chart_type == "Scatter plot":
            x_col = st.selectbox("X-axis numeric column", numeric_columns, key="scatter_x")
            y_options = [c for c in numeric_columns if c != x_col] or numeric_columns
            y_col = st.selectbox("Y-axis numeric column", y_options, key="scatter_y")
            plot_df = data[[x_col, y_col]].dropna()
            fig = px.scatter(plot_df, x=x_col, y=y_col, title=f"{y_col} vs {x_col}", trendline=None)
        elif chart_type == "Histogram":
            col = st.selectbox("Choose a numeric column", numeric_columns, key="hist_col")
            fig = px.histogram(data, x=col, nbins=25, title=f"Distribution of {col}")
        else:
            col = st.selectbox("Choose a numeric column", numeric_columns, key="box_col")
            fig = px.box(data, y=col, points="outliers", title=f"Spread of {col}")
        st.plotly_chart(fig, use_container_width=True)

    if len(numeric_columns) >= 2:
        st.markdown("#### Correlation heatmap")
        corr = data[numeric_columns].corr(numeric_only=True)
        st.plotly_chart(
            px.imshow(corr, text_auto=".2f", aspect="auto",
                      color_continuous_scale="RdBu_r", zmin=-1, zmax=1,
                      title="Correlation between numeric columns"),
            use_container_width=True
        )

with tab_clean:
    st.subheader("Clean and download your data")
    st.write("Choose optional cleaning operations. The original uploaded dataset is not changed.")
    cleaned = data.copy()
    drop_duplicates = st.checkbox("Remove duplicate rows")
    fill_missing = st.checkbox("Fill missing values")
    if drop_duplicates:
        cleaned = cleaned.drop_duplicates()
    if fill_missing:
        for column in cleaned.columns:
            if pd.api.types.is_numeric_dtype(cleaned[column]):
                if cleaned[column].notna().any():
                    cleaned[column] = cleaned[column].fillna(cleaned[column].median())
            else:
                mode = cleaned[column].mode(dropna=True)
                if not mode.empty:
                    cleaned[column] = cleaned[column].fillna(mode.iloc[0])
    st.metric("Rows after selected cleaning", f"{len(cleaned):,}")
    st.dataframe(cleaned.head(15), use_container_width=True)
    st.download_button(
        "⬇️ Download cleaned CSV",
        data=make_csv_download(cleaned),
        file_name="cleaned_dataset.csv",
        mime="text/csv",
        use_container_width=True,
    )

with tab_report:
    st.subheader("Download your analysis report")
    st.write("The report contains dataset dimensions, missing-cell count, data types, and descriptive statistics.")
    report = make_text_report(data)
    st.download_button(
        "📄 Download analysis report (.txt)",
        data=report.encode("utf-8"),
        file_name="data_analysis_report.txt",
        mime="text/plain",
        use_container_width=True,
    )
    with st.expander("Preview report"):
        st.code(report, language="text")

st.sidebar.divider()
st.sidebar.caption("Smart Data Analytics Dashboard • Built with Python and Streamlit")
st.sidebar.caption("Tip: Do not upload confidential or personal data to a public deployment.")
