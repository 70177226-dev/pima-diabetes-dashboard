import streamlit as st
import pandas as pd
import numpy as np

from filters import load_data, clean_data, apply_filters, get_summary_stats
from charts import (
    pie_chart, histogram, line_chart, bar_chart, scatter_plot,
    box_plot, heatmap, area_chart, count_plot, violin_plot
)

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Pima Diabetes Dashboard",
    page_icon="⬡",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Global CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Bebas+Neue&family=DM+Sans:wght@300;400;600&display=swap');

html, body, [class*="css"]  {
    background-color: #0a0a0a !important;
    color: #ffffff !important;
    font-family: 'DM Sans', sans-serif !important;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #111111 !important;
    border-right: 2px solid #FFD600 !important;
}
section[data-testid="stSidebar"] * { color: #ffffff !important; }

/* KPI Cards */
.kpi-card {
    background: #141414;
    border: 1px solid #2a2a2a;
    border-top: 3px solid #FFD600;
    border-radius: 4px;
    padding: 18px 20px 14px;
    text-align: center;
}
.kpi-value {
    font-family: 'Bebas Neue', sans-serif;
    font-size: 2.4rem;
    color: #FFD600;
    line-height: 1;
}
.kpi-label {
    font-size: 0.72rem;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: #888888;
    margin-top: 4px;
}
.kpi-sub {
    font-size: 0.78rem;
    color: #555555;
    margin-top: 2px;
}

/* Section header */
.section-title {
    font-family: 'Bebas Neue', sans-serif;
    font-size: 1.1rem;
    letter-spacing: 0.15em;
    color: #FFD600;
    border-bottom: 1px solid #2a2a2a;
    padding-bottom: 4px;
    margin-bottom: 12px;
}

/* Dashboard title */
.dash-title {
    font-family: 'Bebas Neue', sans-serif;
    font-size: 3.2rem;
    letter-spacing: 0.08em;
    color: #ffffff;
    line-height: 1;
}
.dash-sub {
    font-size: 0.85rem;
    color: #888888;
    letter-spacing: 0.06em;
    margin-top: 2px;
}
.yellow { color: #FFD600; }

/* Streamlit elements */
div[data-testid="stMetric"] { display: none; }
.stSelectbox label, .stMultiSelect label, .stSlider label, .stTextInput label {
    color: #aaaaaa !important; font-size: 0.78rem !important; letter-spacing: 0.08em;
}
.stButton button {
    background: #FFD600 !important; color: #0a0a0a !important;
    font-weight: 700 !important; border: none !important;
    border-radius: 2px !important; letter-spacing: 0.05em;
}
.stButton button:hover { background: #ffffff !important; }

/* Plot backgrounds */
.stPlotlyChart, .stPyplot { background: transparent !important; }

/* Divider */
hr { border-color: #2a2a2a !important; }

/* DataFrame */
.stDataFrame { border: 1px solid #2a2a2a !important; }
</style>
""", unsafe_allow_html=True)

# ── Load Data ─────────────────────────────────────────────────────────────────
@st.cache_data
def get_data():
    df_raw = load_data()
    df_clean = clean_data(df_raw)
    return df_raw, df_clean

df_raw, df_clean = get_data()

# ── SIDEBAR ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style='padding: 10px 0 18px;'>
        <div style='font-family:Bebas Neue,sans-serif;font-size:1.6rem;color:#FFD600;letter-spacing:0.1em;'>
        ⬡ FILTERS
        </div>
        <div style='font-size:0.72rem;color:#555;letter-spacing:0.08em;'>PIMA DIABETES DASHBOARD</div>
    </div>
    """, unsafe_allow_html=True)

    # Category filter
    outcome_opts = st.multiselect(
        "DIABETES STATUS",
        options=["Diabetic", "Non-Diabetic"],
        default=["Diabetic", "Non-Diabetic"],
    )

    # Age range slider
    age_range = st.slider("AGE RANGE", 21, 81, (21, 81))

    # Glucose range slider
    glucose_range = st.slider("GLUCOSE RANGE (mg/dL)", 44, 199, (44, 199))

    # BMI range slider
    bmi_range = st.slider("BMI RANGE", 18.0, 68.0, (18.0, 68.0), step=0.5)

    # Search
    search_text = st.text_input("SEARCH / TEXT FILTER", placeholder="e.g. 50, 0.5 ...")

    st.markdown("<hr>", unsafe_allow_html=True)

    # Reset
    if st.button("⟳  RESET ALL FILTERS"):
        st.rerun()

    st.markdown("""
    <div style='font-size:0.7rem;color:#444;margin-top:24px;line-height:1.6;'>
    Dataset: UCI ML Repository<br>
    768 patients · 8 features<br>
    Pima Indians Diabetes DB
    </div>
    """, unsafe_allow_html=True)

# ── Apply filters ─────────────────────────────────────────────────────────────
df_filtered = apply_filters(
    df_clean,
    outcome_filter=outcome_opts,
    age_range=age_range,
    glucose_range=glucose_range,
    bmi_range=bmi_range,
    search_text=search_text,
)

stats = get_summary_stats(df_filtered)

# ── HEADER ────────────────────────────────────────────────────────────────────
col_h1, col_h2 = st.columns([3, 1])
with col_h1:
    st.markdown("""
    <div class='dash-title'>PIMA <span class='yellow'>DIABETES</span><br>ANALYTICS DASHBOARD</div>
    <div class='dash-sub'>EXPLORATORY DATA ANALYSIS · PIMA INDIANS DIABETES DATASET · UCI ML REPOSITORY</div>
    """, unsafe_allow_html=True)
with col_h2:
    st.markdown(f"""
    <div style='text-align:right;padding-top:12px;'>
        <div style='font-size:0.72rem;color:#555;letter-spacing:0.1em;'>SHOWING</div>
        <div style='font-family:Bebas Neue,sans-serif;font-size:2.8rem;color:#FFD600;line-height:1;'>
        {stats['total']}</div>
        <div style='font-size:0.72rem;color:#555;letter-spacing:0.08em;'>OF 768 RECORDS</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<hr>", unsafe_allow_html=True)

# ── KPI CARDS ─────────────────────────────────────────────────────────────────
k1, k2, k3, k4, k5, k6 = st.columns(6)

def kpi(col, value, label, sub=""):
    col.markdown(f"""
    <div class='kpi-card'>
        <div class='kpi-value'>{value}</div>
        <div class='kpi-label'>{label}</div>
        <div class='kpi-sub'>{sub}</div>
    </div>
    """, unsafe_allow_html=True)

kpi(k1, stats["total"], "Total Records")
kpi(k2, stats["diabetic"], "Diabetic", f"{stats['diabetic']/max(stats['total'],1)*100:.1f}% of total")
kpi(k3, stats["non_diabetic"], "Non-Diabetic", f"{stats['non_diabetic']/max(stats['total'],1)*100:.1f}% of total")
kpi(k4, f"{stats['avg_glucose']:.0f}" if not np.isnan(stats['avg_glucose']) else "—", "Avg Glucose", "mg/dL")
kpi(k5, f"{stats['avg_bmi']:.1f}" if not np.isnan(stats['avg_bmi']) else "—", "Avg BMI", "kg/m²")
kpi(k6, f"{stats['avg_age']:.0f}" if not np.isnan(stats['avg_age']) else "—", "Avg Age", "years")

st.markdown("<br>", unsafe_allow_html=True)

# ── ROW 1: Pie + Histogram ────────────────────────────────────────────────────
st.markdown("<div class='section-title'>DISTRIBUTION OVERVIEW</div>", unsafe_allow_html=True)
r1c1, r1c2 = st.columns([1, 1.6])
with r1c1:
    if len(df_filtered) > 0:
        st.pyplot(pie_chart(df_filtered), use_container_width=True)
    else:
        st.info("No data for selected filters.")
with r1c2:
    hist_col = st.selectbox("Select feature for histogram", 
                             ["Glucose","BMI","Age","BloodPressure","Insulin","DiabetesPedigreeFunction"],
                             label_visibility="visible")
    if len(df_filtered) > 0:
        st.pyplot(histogram(df_filtered, hist_col), use_container_width=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── ROW 2: Line + Bar ─────────────────────────────────────────────────────────
st.markdown("<div class='section-title'>TRENDS & COMPARISONS</div>", unsafe_allow_html=True)
r2c1, r2c2 = st.columns(2)
with r2c1:
    if len(df_filtered) > 0:
        st.pyplot(line_chart(df_filtered), use_container_width=True)
with r2c2:
    if len(df_filtered) > 0:
        st.pyplot(bar_chart(df_filtered), use_container_width=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── ROW 3: Scatter + Box ──────────────────────────────────────────────────────
st.markdown("<div class='section-title'>RELATIONSHIPS & SPREAD</div>", unsafe_allow_html=True)
r3c1, r3c2 = st.columns([1.2, 1])
with r3c1:
    if len(df_filtered) > 0:
        st.pyplot(scatter_plot(df_filtered), use_container_width=True)
with r3c2:
    if len(df_filtered) > 0:
        st.pyplot(box_plot(df_filtered), use_container_width=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── ROW 4: Heatmap (full width) ───────────────────────────────────────────────
st.markdown("<div class='section-title'>CORRELATION HEATMAP</div>", unsafe_allow_html=True)
if len(df_filtered) > 1:
    st.pyplot(heatmap(df_filtered), use_container_width=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── ROW 5: Area + Count + Violin ─────────────────────────────────────────────
st.markdown("<div class='section-title'>CATEGORICAL & DENSITY ANALYSIS</div>", unsafe_allow_html=True)
r5c1, r5c2, r5c3 = st.columns(3)
with r5c1:
    if len(df_filtered) > 0:
        st.pyplot(area_chart(df_filtered), use_container_width=True)
with r5c2:
    if len(df_filtered) > 0:
        st.pyplot(count_plot(df_filtered), use_container_width=True)
with r5c3:
    if len(df_filtered) > 0:
        st.pyplot(violin_plot(df_filtered), use_container_width=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── Raw Data Table ────────────────────────────────────────────────────────────
with st.expander("▶  VIEW RAW DATA TABLE", expanded=False):
    st.markdown(f"<div style='font-size:0.78rem;color:#888;margin-bottom:8px;'>{len(df_filtered)} records shown</div>", unsafe_allow_html=True)
    display_df = df_filtered.copy()
    display_df["Outcome"] = display_df["Outcome"].map({0:"Non-Diabetic", 1:"Diabetic"})
    st.dataframe(display_df, use_container_width=True, height=320)

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("""
<hr>
<div style='text-align:center;font-size:0.72rem;color:#333;padding:8px 0 4px;letter-spacing:0.08em;'>
PIMA INDIANS DIABETES DASHBOARD · EXPLORATORY DATA ANALYSIS · UCI ML REPOSITORY
</div>
""", unsafe_allow_html=True)
