# ================================================================
# ZIPPTO NIGHT OWL | PORTFOLIO-GRADE STREAMLIT DASHBOARD
# Actual project data only | Interactive Plotly visualisations
# ================================================================

import json
from pathlib import Path

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import streamlit as st

# ----------------------------- PAGE SETUP -----------------------------
st.set_page_config(
    page_title="Zippto Night Owl | Business Intelligence",
    page_icon="🌙",
    layout="wide",
    initial_sidebar_state="expanded",
)

DATA = Path("data")

# ----------------------------- DESIGN SYSTEM -----------------------------
NAVY = "#172B4D"
NAVY_2 = "#243B5A"
INK = "#1D2A3A"
MUTED = "#718096"
CANVAS = "#EAF0F7"
PANEL = "#FFFFFF"
TEAL = "#12A594"
CORAL = "#E56B6F"
BLUE = "#4385D1"
AMBER = "#E6A23C"
PURPLE = "#8067C7"
GREEN = "#239B75"
GRID = "#E7EDF4"


# ----------------------------- DESIGN SYSTEM -----------------------------
NAVY = "#090D1F"
NAVY_2 = "#151B35"
INK = "#F4F2FF"
MUTED = "#A7B0C8"
CANVAS = "#0B1020"
PANEL = "#151B35"

TEAL = "#00D68F"
CORAL = "#FF4FA3"
BLUE = "#48C9F5"
AMBER = "#D6A400"
PURPLE = "#9B6DFF"
GREEN = "#00D68F"
DARK_PINK = "#C2185B"
LIGHT_PINK = "#FF9BCB"
GRID = "#303956"

st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Manrope:wght@500;600;700;800&display=swap');

    html, body, [class*="css"] {{
        font-family:'DM Sans',sans-serif;
        color:{INK};
    }}

    .stApp {{
        background:
        radial-gradient(circle at 10% 5%, #24143F 0%, transparent 30%),
        radial-gradient(circle at 90% 20%, #102D43 0%, transparent 28%),
        linear-gradient(135deg,#090D1F 0%,#10152B 50%,#111C30 100%);
    }}

    [data-testid="stHeader"] {{
        background:rgba(9,13,31,.95);
    }}

    [data-testid="stSidebar"] {{
        background:linear-gradient(180deg,#090D1F 0%,#1B1235 55%,#102D35 100%);
        border-right:1px solid #303956;
    }}

    [data-testid="stSidebar"] * {{
        color:#F4F2FF !important;
    }}

    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {{
        color:#C5CBE0 !important;
    }}

    [data-testid="stSidebar"] [data-testid="stWidgetLabel"] {{
        color:#FF9BCB !important;
    }}

    .block-container {{
        padding-top:1.4rem;
        padding-bottom:2.4rem;
        max-width:1500px;
    }}

    .hero {{
        background:linear-gradient(115deg,#15102F 0%,#34205A 48%,#075B60 100%);
        padding:28px 32px;
        border-radius:20px;
        color:white;
        margin-bottom:20px;
        border:1px solid #65508F;
        box-shadow:0 12px 35px rgba(0,0,0,.35);
        position:relative;
        overflow:hidden;
    }}

    .hero:after {{
        content:"";
        position:absolute;
        width:260px;
        height:260px;
        border:1px solid rgba(255,255,255,.2);
        border-radius:50%;
        right:-55px;
        top:-120px;
        box-shadow:0 0 0 28px rgba(255,255,255,.035),
        0 0 0 58px rgba(255,255,255,.025);
    }}

    .hero-kicker {{
        color:#00D68F;
        font-size:11px;
        font-weight:800;
        letter-spacing:2px;
        text-transform:uppercase;
    }}

    .hero-title {{
        font-family:'Manrope',sans-serif;
        font-size:32px;
        line-height:1.2;
        font-weight:800;
        margin:7px 0 5px;
        color:#FFFFFF;
    }}

    .hero-sub {{
        color:#D8D9F4;
        font-size:13px;
        margin:0;
    }}

    .section-title {{
        font-family:'Manrope',sans-serif;
        color:#FF9BCB;
        font-size:20px;
        font-weight:800;
        margin:20px 0 10px;
    }}

    .section-note {{
        color:#A7B0C8;
        font-size:12px;
        margin-top:-7px;
        margin-bottom:12px;
    }}

    .kpi {{
        background:linear-gradient(145deg,#1B2341 0%,#11182F 100%);
        border:1px solid #394464;
        border-radius:16px;
        padding:17px 16px 14px;
        box-shadow:0 7px 22px rgba(0,0,0,.30);
        min-height:120px;
        position:relative;
        overflow:hidden;
        transition:transform .2s ease, box-shadow .2s ease;
    }}

    .kpi:hover {{
        transform:translateY(-4px);
        box-shadow:0 10px 28px rgba(0,214,143,.12);
    }}

    .kpi:before {{
        content:"";
        position:absolute;
        left:0;
        top:0;
        bottom:0;
        width:5px;
        background:var(--accent,#48C9F5);
        box-shadow:0 0 15px var(--accent,#48C9F5);
    }}

    .kpi-label {{
        color:#B8C1D9;
        font-size:11px;
        font-weight:700;
        letter-spacing:.55px;
        text-transform:uppercase;
    }}

    

    
    .kpi-value {{
        color:var(--accent,#48C9F5);
            font-family:'Manrope',sans-serif;
        font-size: clamp(14px, 1.35vw, 20px);
        font-weight:800;
        margin-top:9px;
        line-height:1.2;
        white-space:nowrap;
        word-break:keep-all;
        letter-spacing:-0.8px;
        text-shadow:0 0 14px rgba(72,201,245,.12);
    }}


    .kpi-foot {{
        color:#A7B0C8;
        font-size:10px;
        margin-top:7px;
    }}

    .panel {{
        background:#151B35;
        border:1px solid #303956;
        border-radius:16px;
        padding:13px 14px 5px;
        box-shadow:0 5px 18px rgba(0,0,0,.25);
        margin-bottom:12px;
    }}

    .insight {{
        background:linear-gradient(100deg,#192C39,#291A3D);
        border-left:5px solid #00D68F;
        border-radius:11px;
        padding:15px 17px;
        color:#E8F4F5;
        font-size:13px;
        margin:12px 0 19px;
    }}

    .small-muted {{
        color:#A7B0C8;
        font-size:11px;
    }}

    div[data-testid="stMetric"] {{
        background:#151B35;
        border:1px solid #394464;
        border-radius:13px;
        padding:12px;
    }}

    div[data-testid="stMetric"] label {{
        color:#FF9BCB !important;
    }}

    div[data-testid="stMetric"] [data-testid="stMetricValue"] {{
        color:#00D68F !important;
    }}

    [data-testid="stDataFrame"] {{
        border:1px solid #394464;
        border-radius:12px;
    }}

    .stSelectbox, .stMultiSelect, .stDateInput {{
        color:#F4F2FF;
    }}

    </style>
    """,
    unsafe_allow_html=True,
)


# ----------------------------- DATA LOADING -----------------------------
@st.cache_data
def read_csv(filename):
@st.cache_data
def read_csv(filename):
    path = DATA / filename

    if path.exists():
        return pd.read_csv(path)

    compressed_path = DATA / (filename + ".gz")

    if compressed_path.exists():
        return pd.read_csv(compressed_path, compression="gzip")

    root_path = Path(filename)

    if root_path.exists():
        return pd.read_csv(root_path)

    raise FileNotFoundError(f"Missing file: {filename}")
def load_data():
    orders = read_csv("m2_order_level.csv")
    cleaned = read_csv("cleaned_orders.csv")
    exp_orders = read_csv("m4_experiment_orders.csv")
    city_summary = read_csv("m2_city_summary.csv")
    day_night = read_csv("m2_night_day_summary.csv")
    exp_summary = read_csv("m4_experiment_summary.csv")
    exp_contribution = read_csv("m4_contribution_summary.csv")
    weekly = read_csv("m4_weekly_novelty.csv")

    # Parse mixed IST timestamps safely: naive values are already IST;
    # timezone-aware values are converted to IST.
    def parse_ist_value(value):
        if pd.isna(value):
            return pd.NaT
        try:
            stamp = pd.Timestamp(value)
            if stamp.tzinfo is None:
                return stamp.tz_localize("Asia/Kolkata")
            return stamp.tz_convert("Asia/Kolkata")
        except (TypeError, ValueError, OverflowError):
            return pd.NaT

    def parse_ist_series(series):
        parsed = series.map(parse_ist_value)
        return pd.to_datetime(parsed, errors="coerce")

    for df in (orders, cleaned, exp_orders):
        if "created_at_ist" in df.columns:
            df["created_at_ist"] = parse_ist_series(df["created_at_ist"])
        # These source timestamps may contain mixed offsets; normalize to UTC.
        for col in ("created_at", "assigned_at"):
            if col in df.columns:
                df[col] = pd.to_datetime(
                    df[col], errors="coerce", format="mixed", utc=True
                )
    if "order_date" in orders.columns:
        orders["order_date"] = pd.to_datetime(orders["order_date"], errors="coerce")
    else:
        orders["order_date"] = pd.to_datetime(orders["created_at_ist"], errors="coerce").dt.date
        orders["order_date"] = pd.to_datetime(orders["order_date"])
    if "order_date" in exp_orders.columns:
        exp_orders["order_date"] = pd.to_datetime(exp_orders["order_date"], errors="coerce")
    else:
        exp_orders["order_date"] = pd.to_datetime(exp_orders["created_at_ist"], errors="coerce").dt.date
        exp_orders["order_date"] = pd.to_datetime(exp_orders["order_date"])

    for df in (orders, cleaned, exp_orders):
        if "city" in df.columns:
            df["city"] = df["city"].fillna("Unknown").astype(str)
    orders["hour"] = pd.to_numeric(orders["hour"], errors="coerce")
    orders["gmv"] = pd.to_numeric(orders["gmv"], errors="coerce").fillna(0)
    orders["contribution"] = pd.to_numeric(orders["contribution"], errors="coerce").fillna(0)
    orders["net_revenue"] = pd.to_numeric(orders["net_revenue"], errors="coerce").fillna(0)
    orders["rider_cost"] = pd.to_numeric(orders["rider_cost"], errors="coerce").fillna(0)
    orders["packaging_cost"] = pd.to_numeric(orders["packaging_cost"], errors="coerce").fillna(0)
    orders["allocated_store_cost"] = pd.to_numeric(orders["allocated_store_cost"], errors="coerce").fillna(0)
    orders["delivered_minutes"] = pd.to_numeric(orders["delivered_minutes"], errors="coerce")
    orders["promised_minutes"] = pd.to_numeric(orders["promised_minutes"], errors="coerce")
    orders["on_time"] = orders["delivered_minutes"].le(orders["promised_minutes"])
    orders["week_start"] = orders["order_date"].dt.to_period("W").astype(str)
    exp_orders["week_start"] = exp_orders["order_date"].dt.to_period("W").astype(str)

    # Original order rows: remove refund adjustment rows; retain delivered/cancelled
    # to match the project repeat-rate denominator used in M3.
    original = cleaned[~cleaned["order_id"].astype(str).str.endswith("-R")].copy()
    if "created_at_ist" in original.columns:
        # Keep only the project analysis window; compare calendar dates in IST.
        original = original[
            original["created_at_ist"].dt.date >= pd.Timestamp("2026-09-28").date()
        ].copy()
        original["hour"] = original["created_at_ist"].dt.hour
        original["hour_band"] = np.where(original["hour"].between(0, 3), "Night", "Day")
        original["order_date"] = original["created_at_ist"].dt.date
        original["order_date"] = pd.to_datetime(original["order_date"])
        original["week_start"] = original["order_date"].dt.to_period("W").astype(str)

    return orders, original, exp_orders, city_summary, day_night, exp_summary, exp_contribution, weekly

try:
    orders, original, exp_orders, city_summary, day_night, exp_summary, exp_contribution, weekly = load_data()
except Exception as e:
    st.error(f"Data loading issue: {e}")
    st.info("Check that app.py is in the project root and all required CSV files are inside the data folder.")
    st.stop()

# ----------------------------- HELPERS -----------------------------
def money(x, decimals=0):
    if pd.isna(x):
        return "—"
    return f"₹{x:,.{decimals}f}"

def pct(x, decimals=1):
    if pd.isna(x):
        return "—"
    return f"{x:.{decimals}f}%"

def kpi(label, value, foot="", accent=BLUE):
    st.markdown(
        f"""<div class="kpi" style="--accent:{accent}">
        <div class="kpi-label">{label}</div><div class="kpi-value">{value}</div>
        <div class="kpi-foot">{foot}</div></div>""",
        unsafe_allow_html=True,
    )

def heading(title, note=None):
    st.markdown(f'<div class="section-title">{title}</div>', unsafe_allow_html=True)
    if note:
        st.markdown(f'<div class="section-note">{note}</div>', unsafe_allow_html=True)
 
def chart_layout(fig, height=330):
    fig.update_layout(
        height=height,
        paper_bgcolor="#151B35",
        plot_bgcolor="#151B35",
        font=dict(
            family="DM Sans",
            color="#F4F2FF",
            size=12
        ),
        margin=dict(l=15, r=15, t=48, b=15),
        title_font=dict(
            family="Manrope",
            size=15,
            color="#FF9BCB"
        ),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1,
            font=dict(color="#E4E7F5")
        ),
        hoverlabel=dict(
            bgcolor="#090D1F",
            font_color="#FFFFFF",
            bordercolor="#9B6DFF"
        ),
    )

    fig.update_xaxes(
        showgrid=False,
        linecolor="#394464",
        tickfont=dict(color="#C5CBE0"),
        title_font=dict(color="#48C9F5")
    )

    fig.update_yaxes(
        showgrid=True,
        gridcolor="#050F2D",
        zerolinecolor="#A7B0C8",
        tickfont=dict(color="#C5CBE0"),
        title_font=dict(color="#48C9F5")
    )

    return fig


def show_chart(fig, key):
    st.plotly_chart(chart_layout(fig), use_container_width=True, config={"displaylogo": False}, key=key)

# ----------------------------- SIDEBAR -----------------------------
with st.sidebar:
    st.markdown("## 🌙 ZIPPTO")
    st.markdown("**NIGHT OWL**  ·  BUSINESS INTELLIGENCE")
    st.markdown("---")
    page = st.radio(
        "DASHBOARD PAGES",
        ["Executive Overview", "Night vs Day", "City Profitability", "Experiment Analysis", "Customer Insights"],
        label_visibility="visible",
    )
    st.markdown("---")
    st.markdown("### FILTERS")
    cities = sorted(orders["city"].dropna().unique().tolist())
    selected_cities = st.multiselect("City", cities, default=cities)
    bands = ["Day", "Night"]
    selected_bands = st.multiselect("Hour band", bands, default=bands)
    min_date = orders["order_date"].min().date()
    max_date = orders["order_date"].max().date()
    date_range = st.date_input("Order date range", value=(min_date, max_date), min_value=min_date, max_value=max_date)
    groups = sorted(exp_orders["experiment_group"].dropna().unique().tolist())
    selected_groups = st.multiselect("Experiment group", groups, default=groups)
    st.markdown("---")
    st.caption("Project analysis period: 28 Sep – 23 Nov 2026")
    st.caption("All monetary values are INR (₹).")

if isinstance(date_range, tuple) and len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date, end_date = min_date, max_date

filtered = orders[
    orders["city"].isin(selected_cities)
    & orders["hour_band"].isin(selected_bands)
    & orders["order_date"].dt.date.between(start_date, end_date)
].copy()
filtered_exp = exp_orders[
    exp_orders["city"].isin(selected_cities)
    & exp_orders["experiment_group"].isin(selected_groups)
    & exp_orders["order_date"].dt.date.between(start_date, end_date)
].copy()
filtered_original = original[
    original["city"].isin(selected_cities)
    & original["hour_band"].isin(selected_bands)
    & original["order_date"].dt.date.between(start_date, end_date)
].copy()

# ----------------------------- HEADER -----------------------------
st.markdown(
    """
    <div class="hero">
      <div class="hero-kicker">ZIPPTO NIGHT OWL · DATA ANALYTICS PROJECT</div>
      <div class="hero-title">After Dark, At What Cost?</div>
      <p class="hero-sub">A business intelligence view of late-night delivery performance, unit economics and free-delivery experimentation.</p>
    </div>
    """,
    unsafe_allow_html=True,
)
st.markdown(
    f'<div class="small-muted">Showing {len(filtered):,} delivered orders · {start_date:%d %b %Y} to {end_date:%d %b %Y} · Selected cities: {len(selected_cities)}</div>',
    unsafe_allow_html=True,
)

# ----------------------------- EXECUTIVE OVERVIEW -----------------------------
if page == "Executive Overview":
    heading("Executive snapshot", "Core business KPIs · all figures respond to the sidebar filters")
    n = len(filtered)
    gmv = filtered["gmv"].sum()
    aov = gmv / n if n else np.nan
    contribution = filtered["contribution"].sum()
    cpo = contribution / n if n else np.nan
    ontime = filtered["on_time"].mean() * 100 if n else np.nan
    night = filtered[filtered["hour_band"] == "Night"]
    night_customers = filtered_original[filtered_original["hour_band"] == "Night"].groupby("customer_id").size()
    repeat = (night_customers.ge(2).mean() * 100) if len(night_customers) else np.nan

    cols = st.columns(5)
    with cols[0]: kpi("Delivered orders", f"{n:,}", "Delivered order records", BLUE)
    with cols[1]: kpi("Delivered GMV", money(gmv), "GMV before refund adjustment", TEAL)
    with cols[2]: kpi("Average order value", money(aov, 2), "GMV ÷ delivered orders", PURPLE)
    with cols[3]: kpi("Contribution / order", money(cpo, 2), "After allocated store cost", CORAL if cpo < 0 else GREEN)
    with cols[4]: kpi("On-time delivery", pct(ontime), "Delivered within promised minutes", AMBER)

    st.markdown('<div class="insight">The dashboard separates order growth from profitability: higher late-night volume does not automatically mean positive contribution.</div>', unsafe_allow_html=True)

    heading("Business performance", "Explore the charts: hover for values, drag to zoom, and use the legend to isolate categories.")
    c1, c2 = st.columns(2)
    with c1:
        trend = filtered.groupby(["order_date", "hour_band"], as_index=False).agg(gmv=("gmv", "sum"), orders=("order_id", "nunique"))
        fig = px.line(trend, x="order_date", y="gmv", color="hour_band", markers=True,
                      color_discrete_map={"Day": TEAL, "Night": CORAL}, title="Daily GMV trend · Day vs Night",
                      labels={"order_date":"Order date","gmv":"GMV (₹)","hour_band":"Hour band"})
        show_chart(fig, "exec_gmv_trend")
    with c2:
        compare = filtered.groupby("hour_band", as_index=False).agg(
            orders=("order_id","nunique"), contribution=("contribution","sum"),
            revenue=("net_revenue","sum"), rider_cost=("rider_cost","sum"))
        fig = px.bar(compare, x="hour_band", y=["revenue","rider_cost"], barmode="group",
                     color_discrete_sequence=[BLUE, AMBER], title="Net revenue vs rider cost",
                     labels={"value":"Amount (₹)","hour_band":"Hour band","variable":"Measure"})
        show_chart(fig, "exec_revenue_cost")
    c3, c4 = st.columns(2)
    with c3:
        city = filtered.groupby(["city","hour_band"], as_index=False).agg(contribution=("contribution","sum"))
        fig = px.bar(city, x="city", y="contribution", color="hour_band", barmode="group",
                     color_discrete_map={"Day":TEAL,"Night":CORAL}, title="Contribution by city and hour band",
                     labels={"city":"City","contribution":"Contribution (₹)","hour_band":"Hour band"})
        show_chart(fig, "exec_city_contribution")
    with c4:
        hourly = filtered.groupby("hour", as_index=False).agg(orders=("order_id","nunique"), contribution=("contribution","sum"))
        fig = px.area(hourly, x="hour", y="orders", markers=True, title="Order volume by hour",
                      color_discrete_sequence=[PURPLE], labels={"hour":"Hour of day","orders":"Delivered orders"})
        show_chart(fig, "exec_hourly")
    c5, c6 = st.columns(2)
    with c5:
        fig = px.scatter(filtered, x="gmv", y="contribution", color="hour_band",
                         color_discrete_map={"Day":TEAL,"Night":CORAL}, opacity=.45,
                         hover_data=["city","hour","order_id"], title="Order-level GMV vs contribution",
                         labels={"gmv":"GMV (₹)","contribution":"Contribution (₹)","hour_band":"Hour band"})
        show_chart(fig, "exec_scatter")
    with c6:
        mix = filtered.groupby("hour_band", as_index=False).agg(orders=("order_id","nunique"))
        fig = px.pie(mix, names="hour_band", values="orders", hole=.62,
                     color="hour_band", color_discrete_map={"Day":TEAL,"Night":CORAL},
                     title="Delivered order mix")
        fig.update_traces(textposition="inside", textinfo="percent+label")
        show_chart(fig, "exec_mix")

    heading("Quick drill-down", "Select and inspect the underlying city × hour-band performance.")
    drill = filtered.groupby(["city","hour_band"], as_index=False).agg(
        orders=("order_id","nunique"), gmv=("gmv","sum"), net_revenue=("net_revenue","sum"),
        contribution=("contribution","sum"), contribution_per_order=("contribution","mean"),
        on_time_pct=("on_time","mean"))
    drill["on_time_pct"] *= 100
    st.dataframe(drill.sort_values("contribution"), use_container_width=True, hide_index=True)

# ----------------------------- NIGHT VS DAY -----------------------------
elif page == "Night vs Day":
    heading("Night vs Day economics", "Compare service volume, revenue, costs and order-level profitability.")
    summary = filtered.groupby("hour_band", as_index=False).agg(
        orders=("order_id","nunique"), gmv=("gmv","sum"), revenue=("net_revenue","sum"),
        rider=("rider_cost","sum"), packaging=("packaging_cost","sum"),
        store=("allocated_store_cost","sum"), contribution=("contribution","sum"),
        on_time=("on_time","mean"))
    summary["aov"] = summary["gmv"] / summary["orders"].replace(0,np.nan)
    summary["contribution_per_order"] = summary["contribution"] / summary["orders"].replace(0,np.nan)
    cols = st.columns(5)
    total_orders = len(filtered)
    night_orders = int((filtered["hour_band"]=="Night").sum())
    night_share = night_orders / total_orders * 100 if total_orders else np.nan
    night_cpo = summary.loc[summary.hour_band=="Night","contribution_per_order"]
    day_cpo = summary.loc[summary.hour_band=="Day","contribution_per_order"]
    with cols[0]: kpi("Delivered orders", f"{total_orders:,}", "Current filter", BLUE)
    with cols[1]: kpi("Night order share", pct(night_share), "Night = 00:00–03:59 IST", PURPLE)
    with cols[2]: kpi("Night contribution / order", money(night_cpo.iloc[0],2) if len(night_cpo) else "—", "Fully loaded", CORAL)
    with cols[3]: kpi("Day contribution / order", money(day_cpo.iloc[0],2) if len(day_cpo) else "—", "Fully loaded", TEAL)
    with cols[4]: kpi("Night delivered orders", f"{night_orders:,}", "Delivered only", AMBER)

    c1,c2 = st.columns(2)
    with c1:
        fig=px.bar(summary,x="hour_band",y=["revenue","rider","packaging","store"],barmode="group",
                   color_discrete_sequence=[BLUE,AMBER,PURPLE,CORAL],title="Revenue and cost stack by hour band",
                   labels={"value":"Amount (₹)","hour_band":"Hour band","variable":"Financial line"})
        show_chart(fig,"nd_cost_stack")
    with c2:
        fig=px.bar(summary,x="hour_band",y="contribution_per_order",color="hour_band",
                   color_discrete_map={"Day":TEAL,"Night":CORAL},title="Fully loaded contribution per delivered order",
                   labels={"contribution_per_order":"Contribution / order (₹)","hour_band":"Hour band"})
        fig.add_hline(y=0,line_dash="dash",line_color=NAVY)
        show_chart(fig,"nd_cpo")
    c1,c2=st.columns(2)
    with c1:
        hourly=filtered.groupby(["hour","hour_band"],as_index=False).agg(orders=("order_id","nunique"))
        fig=px.area(hourly,x="hour",y="orders",color="hour_band",markers=True,
                    color_discrete_map={"Day":TEAL,"Night":CORAL},title="Hourly delivered order pattern",
                    labels={"hour":"Hour (IST)","orders":"Delivered orders"})
        show_chart(fig,"nd_hourly")
    with c2:
        fig=px.box(filtered,x="hour_band",y="contribution",color="hour_band",
                   color_discrete_map={"Day":TEAL,"Night":CORAL},points="outliers",
                   title="Contribution distribution per order",
                   labels={"hour_band":"Hour band","contribution":"Contribution per order (₹)"})
        show_chart(fig,"nd_box")
    c1,c2=st.columns(2)
    with c1:
        daily=filtered.groupby(["order_date","hour_band"],as_index=False).agg(contribution=("contribution","sum"))
        fig=px.line(daily,x="order_date",y="contribution",color="hour_band",markers=True,
                    color_discrete_map={"Day":TEAL,"Night":CORAL},title="Daily contribution trend",
                    labels={"order_date":"Date","contribution":"Contribution (₹)"})
        fig.add_hline(y=0,line_dash="dash",line_color=NAVY)
        show_chart(fig,"nd_daily_contribution")
    with c2:
        fig=px.scatter(filtered,x="delivered_minutes",y="promised_minutes",color="hour_band",
                       color_discrete_map={"Day":TEAL,"Night":CORAL},opacity=.5,
                       title="Actual vs promised delivery minutes",
                       labels={"delivered_minutes":"Actual delivery (min)","promised_minutes":"Promised delivery (min)"})
        show_chart(fig,"nd_delivery_scatter")
    st.dataframe(summary, use_container_width=True, hide_index=True)

# ----------------------------- CITY PROFITABILITY -----------------------------
elif page == "City Profitability":
    heading("City profitability", "Find where night operations create or destroy contribution.")
    city = filtered.groupby("city",as_index=False).agg(
        orders=("order_id","nunique"),gmv=("gmv","sum"),revenue=("net_revenue","sum"),
        rider=("rider_cost","sum"),packaging=("packaging_cost","sum"),
        store=("allocated_store_cost","sum"),contribution=("contribution","sum"),
        on_time=("on_time","mean"))
    city["contribution_per_order"]=city["contribution"]/city["orders"].replace(0,np.nan)
    city["aov"]=city["gmv"]/city["orders"].replace(0,np.nan)
    worst=city.sort_values("contribution_per_order").head(1)
    cols=st.columns(5)
    with cols[0]: kpi("Cities in view",str(len(city)),"Selected cities",BLUE)
    with cols[1]: kpi("Delivered orders",f"{city.orders.sum():,}","Across selected cities",TEAL)
    with cols[2]: kpi("Total contribution",money(city.contribution.sum()),"After allocated store cost",CORAL if city.contribution.sum()<0 else GREEN)
    with cols[3]: kpi("Best city · ₹/order",money(city.contribution_per_order.max(),2),"Fully loaded",GREEN)
    with cols[4]: kpi("Lowest city · ₹/order",money(worst.contribution_per_order.iloc[0],2) if len(worst) else "—",worst.city.iloc[0] if len(worst) else "",CORAL)

    by=filtered.groupby(["city","hour_band"],as_index=False).agg(
        contribution=("contribution","sum"),orders=("order_id","nunique"))
    by["contribution_per_order"]=by["contribution"]/by["orders"].replace(0,np.nan)
    c1,c2=st.columns(2)
    with c1:
        fig=px.bar(by,x="city",y="contribution_per_order",color="hour_band",barmode="group",
                   color_discrete_map={"Day":TEAL,"Night":CORAL},title="Contribution per order by city",
                   labels={"city":"City","contribution_per_order":"Contribution / order (₹)","hour_band":"Hour band"})
        fig.add_hline(y=0,line_dash="dash",line_color=NAVY)
        show_chart(fig,"city_cpo")
    with c2:
        fig=px.bar(city.sort_values("contribution"),x="city",y="contribution",
                   color="contribution",color_continuous_scale=["#E56B6F","#F2C078","#12A594"],
                   title="Total contribution by city",
                   labels={"city":"City","contribution":"Contribution (₹)"})
        show_chart(fig,"city_total")
    c1,c2=st.columns(2)
    with c1:
        fig=px.scatter(city,x="orders",y="contribution_per_order",size="gmv",color="city",
                       hover_data=["aov","on_time"],title="City scale vs unit economics",
                       labels={"orders":"Delivered orders","contribution_per_order":"Contribution / order (₹)"})
        fig.add_hline(y=0,line_dash="dash",line_color=NAVY)
        show_chart(fig,"city_scatter")
    with c2:
        fig=px.bar(city,x="city",y=["revenue","rider","packaging","store"],barmode="group",
                   color_discrete_sequence=[BLUE,AMBER,PURPLE,CORAL],title="Revenue and operating costs by city",
                   labels={"value":"Amount (₹)","city":"City","variable":"Financial line"})
        show_chart(fig,"city_costs")
    c1,c2=st.columns(2)
    with c1:
        city_day=filtered.groupby(["city","hour_band"],as_index=False).agg(gmv=("gmv","sum"))
        fig=px.bar(city_day,x="city",y="gmv",color="hour_band",barmode="group",
                   color_discrete_map={"Day":TEAL,"Night":CORAL},title="GMV by city and hour band",
                   labels={"city":"City","gmv":"GMV (₹)","hour_band":"Hour band"})
        show_chart(fig,"city_gmv")
    with c2:
        city["on_time_pct"]=city["on_time"]*100
        fig=px.bar(city,x="city",y="on_time_pct",color="on_time_pct",
                   color_continuous_scale=["#E56B6F","#E6A23C","#12A594"],
                   title="On-time delivery rate by city",labels={"city":"City","on_time_pct":"On-time (%)"})
        show_chart(fig,"city_ontime")
    st.dataframe(city.sort_values("contribution_per_order"),use_container_width=True,hide_index=True)

# ----------------------------- EXPERIMENT ANALYSIS -----------------------------
elif page == "Experiment Analysis":
    heading("Free-delivery experiment", "Experiment summary uses the precomputed assigned-user denominators from M4.")
    es=exp_summary.copy()
    ec=exp_contribution.copy()
    control=es[es.experiment_group=="control"]
    treatment=es[es.experiment_group=="free_delivery"]
    conv_c=float(control.conversion_rate_pct.iloc[0]) if len(control) else np.nan
    conv_t=float(treatment.conversion_rate_pct.iloc[0]) if len(treatment) else np.nan
    orders_c=float(control.orders_per_assigned_user.iloc[0]) if len(control) else np.nan
    orders_t=float(treatment.orders_per_assigned_user.iloc[0]) if len(treatment) else np.nan
    cc=ec[ec.experiment_group=="control"]
    tt=ec[ec.experiment_group=="free_delivery"]
    contrib_c=float(cc.contribution_before_store_cost_per_user.iloc[0]) if len(cc) else np.nan
    contrib_t=float(tt.contribution_before_store_cost_per_user.iloc[0]) if len(tt) else np.nan
    cols=st.columns(5)
    with cols[0]: kpi("Assigned users",f"{int(es.assigned_users.sum()):,}","Both experiment groups",BLUE)
    with cols[1]: kpi("Control conversion",pct(conv_c,2),"Assigned users → converted",TEAL)
    with cols[2]: kpi("Free-delivery conversion",pct(conv_t,2),"Assigned users → converted",PURPLE)
    with cols[3]: kpi("Order/user lift",pct((orders_t/orders_c-1)*100,2) if orders_c else "—","Delivered orders per assigned user",AMBER)
    with cols[4]: kpi("Contribution/user gap",money(contrib_t-contrib_c,2),"Treatment minus control · before store cost",CORAL)

    st.markdown('<div class="insight">Decision lens: free delivery increased delivered orders per assigned user, but contribution before fixed store cost per assigned user was lower. Conversion difference was not statistically significant in the M4 test.</div>',unsafe_allow_html=True)

    c1,c2=st.columns(2)
    with c1:
        fig=px.bar(es,x="experiment_group",y="conversion_rate_pct",color="experiment_group",
                   color_discrete_map={"control":BLUE,"free_delivery":TEAL},title="Conversion rate by experiment group",
                   labels={"experiment_group":"Group","conversion_rate_pct":"Conversion (%)"})
        show_chart(fig,"exp_conversion")
    with c2:
        fig=px.bar(es,x="experiment_group",y="orders_per_assigned_user",color="experiment_group",
                   color_discrete_map={"control":BLUE,"free_delivery":TEAL},title="Delivered orders per assigned user",
                   labels={"experiment_group":"Group","orders_per_assigned_user":"Orders / assigned user"})
        show_chart(fig,"exp_orders_user")
    c1,c2=st.columns(2)
    with c1:
        fig=px.bar(ec,x="experiment_group",y=["net_revenue","rider_cost","packaging_cost","contribution_before_store_cost"],
                   barmode="group",color_discrete_sequence=[BLUE,AMBER,PURPLE,TEAL],
                   title="Revenue, variable costs and contribution",
                   labels={"value":"Amount (₹)","experiment_group":"Group","variable":"Measure"})
        show_chart(fig,"exp_financial")
    with c2:
        fig=px.bar(ec,x="experiment_group",y="contribution_before_store_cost_per_user",
                   color="experiment_group",color_discrete_map={"control":BLUE,"free_delivery":CORAL},
                   title="Contribution before store cost per assigned user",
                   labels={"experiment_group":"Group","contribution_before_store_cost_per_user":"Contribution / user (₹)"})
        fig.add_hline(y=0,line_dash="dash",line_color=NAVY)
        show_chart(fig,"exp_contribution_user")
    c1,c2=st.columns(2)
    with c1:
        wk=weekly.copy()
        if "weekly_lift_pct" in wk.columns:
            fig=px.line(wk,x="week",y="weekly_lift_pct",markers=True,
                        color_discrete_sequence=[PURPLE],title="Weekly order lift trend",
                        labels={"week":"Experiment week","weekly_lift_pct":"Lift (%)"})
            fig.add_hline(y=0,line_dash="dash",line_color=NAVY)
            show_chart(fig,"exp_weekly_lift")
        else:
            st.info("Weekly lift column is not available.")
    with c2:
        exp_city=filtered_exp.groupby(["city","experiment_group"],as_index=False).agg(
            delivered_orders=("order_id","nunique"),gmv=("gmv","sum"))
        fig=px.bar(exp_city,x="city",y="delivered_orders",color="experiment_group",barmode="group",
                   color_discrete_map={"control":BLUE,"free_delivery":TEAL},
                   title="Delivered experiment orders by city",
                   labels={"city":"City","delivered_orders":"Delivered orders","experiment_group":"Group"})
        show_chart(fig,"exp_city_orders")
    st.caption("Experiment KPI cards and group-level financial summaries retain the full M4 assigned-user denominator. The city chart is filtered by selected cities and date range; it shows delivered experiment orders only.")
    st.dataframe(es.merge(ec,on="experiment_group",how="left"),use_container_width=True,hide_index=True)

# ----------------------------- CUSTOMER INSIGHTS -----------------------------
elif page == "Customer Insights":
    heading("Customer behaviour", "Customer frequency, late-night repeat patterns and order-value distribution.")
    cust = filtered_original.copy()
    if "customer_id" not in cust.columns:
        st.error("customer_id is missing from cleaned_orders.csv")
        st.stop()
    night_cust = cust[cust["hour_band"]=="Night"].groupby("customer_id").size()
    day_cust = cust[cust["hour_band"]=="Day"].groupby("customer_id").size()
    all_cust = cust.groupby("customer_id").size()
    night_repeat = night_cust.ge(2).mean()*100 if len(night_cust) else np.nan
    day_repeat = day_cust.ge(2).mean()*100 if len(day_cust) else np.nan
    cols=st.columns(5)
    with cols[0]: kpi("Unique customers",f"{cust.customer_id.nunique():,}","Selected period / cities",BLUE)
    with cols[1]: kpi("Night customers",f"{night_cust.size:,}","Customers with ≥1 night order",PURPLE)
    with cols[2]: kpi("Night repeat rate",pct(night_repeat,2),"Night customers with 2+ orders",TEAL)
    with cols[3]: kpi("Day repeat rate",pct(day_repeat,2),"Day customers with 2+ orders",AMBER)
    with cols[4]: kpi("Orders per customer",f"{len(cust)/cust.customer_id.nunique():.2f}" if cust.customer_id.nunique() else "—","Original orders incl. cancelled",CORAL)

    freq=cust.groupby(["customer_id","hour_band"]).size().reset_index(name="orders")
    c1,c2=st.columns(2)
    with c1:
        freq_plot=freq.groupby(["hour_band","orders"]).size().reset_index(name="customers")
        fig=px.bar(freq_plot,x="orders",y="customers",color="hour_band",barmode="group",
                   color_discrete_map={"Day":TEAL,"Night":CORAL},title="Customer order-frequency distribution",
                   labels={"orders":"Orders per customer","customers":"Number of customers","hour_band":"Hour band"})
        show_chart(fig,"cust_frequency")
    with c2:
        repeat_df=pd.DataFrame({"Customer segment":["Repeat (2+ orders)","One-time (1 order)"],
                                "Customers":[int(night_cust.ge(2).sum()),int(night_cust.eq(1).sum())]})
        fig=px.pie(repeat_df,names="Customer segment",values="Customers",hole=.62,
                   color="Customer segment",color_discrete_map={"Repeat (2+ orders)":TEAL,"One-time (1 order)":AMBER},
                   title="Night customer repeat split")
        fig.update_traces(textposition="inside",textinfo="percent+label")
        show_chart(fig,"cust_repeat")
    # Link order-level delivered GMV to customer-level view for AOV distribution.
    delivered_cust=filtered.groupby("customer_id",as_index=False).agg(
        delivered_orders=("order_id","nunique"),gmv=("gmv","sum"),contribution=("contribution","sum"))
    c1,c2=st.columns(2)
    with c1:
        fig=px.histogram(filtered,x="gmv",nbins=35,color="hour_band",
                         color_discrete_map={"Day":TEAL,"Night":CORAL},barmode="overlay",opacity=.72,
                         title="Delivered order GMV distribution",
                         labels={"gmv":"Order GMV (₹)","count":"Order count","hour_band":"Hour band"})
        show_chart(fig,"cust_gmv_hist")
    with c2:
        fig=px.scatter(delivered_cust,x="delivered_orders",y="gmv",size="delivered_orders",
                       color="contribution",color_continuous_scale=["#E56B6F","#E6A23C","#12A594"],
                       hover_data=["customer_id"],title="Customer order frequency vs GMV",
                       labels={"delivered_orders":"Delivered orders","gmv":"Delivered GMV (₹)","contribution":"Contribution (₹)"})
        show_chart(fig,"cust_scatter")
    c1,c2=st.columns(2)
    with c1:
        hourly_cust=cust.groupby(["hour","hour_band"],as_index=False).agg(customers=("customer_id","nunique"))
        fig=px.line(hourly_cust,x="hour",y="customers",color="hour_band",markers=True,
                    color_discrete_map={"Day":TEAL,"Night":CORAL},title="Unique customers by order hour",
                    labels={"hour":"Hour (IST)","customers":"Unique customers","hour_band":"Hour band"})
        show_chart(fig,"cust_hourly")
    with c2:
        city_repeat=cust.groupby(["city","hour_band"]).agg(
            customers=("customer_id","nunique"),orders=("order_id","nunique")).reset_index()
        fig=px.bar(city_repeat,x="city",y="customers",color="hour_band",barmode="group",
                   color_discrete_map={"Day":TEAL,"Night":CORAL},title="Unique customers by city and hour band",
                   labels={"city":"City","customers":"Unique customers","hour_band":"Hour band"})
        show_chart(fig,"cust_city")
    st.caption("Repeat rate is calculated from original order rows after excluding refund adjustment rows; cancelled orders remain in the frequency denominator to stay consistent with the M3 repeat-rate method.")
    st.dataframe(delivered_cust.sort_values("gmv",ascending=False).head(30),use_container_width=True,hide_index=True)

# ----------------------------- FOOTER -----------------------------
st.markdown("---")
st.markdown(
    '<div class="small-muted">ZIPPTO NIGHT OWL · Portfolio Business Intelligence Dashboard · Built with Streamlit, Pandas and Plotly. '
    'Financial metrics use the project M2 fully-loaded contribution calculation; experiment summaries use M4 outputs.</div>',
    unsafe_allow_html=True,
)
