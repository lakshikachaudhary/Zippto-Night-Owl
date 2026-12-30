from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


DATA_FILE = Path(__file__).resolve().parent / "public_dashboard_summary.csv"


st.set_page_config(
    page_title="Zippto Night Owl | Public Dashboard",
    page_icon="🌙",
    layout="wide",
)

# ---------------------------------------------------------
# ZIPPTO NIGHT OWL ? MIDNIGHT DASHBOARD DESIGN
# ---------------------------------------------------------

st.sidebar.markdown("### Appearance")
night_mode = st.sidebar.toggle("Night mode", value=False)

if night_mode:
    page_bg = "#080D1B"
    panel_bg = "#142039"
    sidebar_bg = "#142039"
    select_bg = "#142039"
    option_bg = "#142039"
    option_hover_bg = "#25365A"
    text_color = "#F1F5FF"
    muted_color = "#FFFFFF"
    border_color = "rgba(148, 163, 184, 0.20)"
    accent_color = "#A99BFF"
    plot_template = "plotly_dark"
    plot_font_color = "#FFFFFF"
    gradient = "radial-gradient(ellipse at 10% 0%, rgba(91,76,190,.16), transparent 35%), #080D1B"
else:
    page_bg = "#EAF1F8"
    panel_bg = "#FFFFFF"
    sidebar_bg = "#CBD9E8"
    select_bg = "#F5F8FC"
    option_bg = "#F5F8FC"
    option_hover_bg = "#D8E5F3"
    text_color = "#172B45"
    muted_color = "#536579"
    border_color = "rgba(65, 94, 130, 0.20)"
    accent_color = "#355C85"
    plot_template = "plotly_white"
    plot_font_color = "#334B68"
    gradient = "radial-gradient(ellipse at 10% 0%, rgba(116,157,204,.18), transparent 42%), #EAF1F8"

theme_css = f"""
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap');

.stApp {{
    background: {gradient};
    color: {text_color};
    font-family: 'DM Sans', sans-serif;
}}

[data-testid="stHeader"] {{
    background: transparent;
}}

[data-testid="stMainBlockContainer"] {{
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1500px;
}}

[data-testid="stSidebar"] {{
    background: {sidebar_bg};
    border-right: 1px solid {border_color};
}}

[data-testid="stSidebar"] * {{
    color: {text_color};
}}

h1, h2, h3 {{
    font-family: 'Space Grotesk', sans-serif !important;
    color: {text_color} !important;
    letter-spacing: -0.5px;
}}

h1 {{
    font-size: 2.55rem !important;
    font-weight: 700 !important;
}}

h2 {{
    font-size: 1.5rem !important;
    font-weight: 600 !important;
}}

p, label, .stMarkdown {{
    color: {text_color};
}}

[data-testid="stMetric"] {{
    background: {panel_bg};
    border: 1px solid {border_color};
    border-radius: 16px;
    padding: 19px 20px;
    min-height: 118px;
    box-shadow: 0 5px 18px rgba(30, 41, 59, 0.06);
    transition: transform 160ms ease, box-shadow 160ms ease;
}}

[data-testid="stMetric"]:hover {{
    transform: translateY(-3px);
    border-color: {accent_color};
    box-shadow: 0 8px 24px rgba(99, 102, 241, 0.10);
}}

[data-testid="stMetricLabel"] {{
    color: {muted_color} !important;
    font-size: 0.83rem !important;
    font-weight: 600 !important;
}}

[data-testid="stMetricValue"] {{
    color: {text_color} !important;
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1.6rem !important;
    font-weight: 700 !important;
}}

[data-testid="stMetricDelta"] {{
    font-size: 0.8rem !important;
}}

[data-testid="stAlert"] {{
    background: {panel_bg};
    border: 1px solid {border_color};
    border-radius: 13px;
}}

div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div {{
    background: {select_bg};
    border: 1px solid {border_color};
    border-radius: 10px;
}}

[data-testid="stDataFrame"] {{
    border: 1px solid {border_color};
    border-radius: 13px;
    overflow: hidden;
}}

hr {{
    border-color: {border_color} !important;
    margin-top: 1.8rem;
    margin-bottom: 1.8rem;
}}

[data-testid="stCaptionContainer"] {{
    color: {muted_color} !important;
}}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h3 {{
    color: {accent_color} !important;
}}

footer, #MainMenu {{
    visibility: hidden;
}}

@media (max-width: 768px) {{
    [data-testid="stMainBlockContainer"] {{
        padding: 1.2rem 1rem 2rem;
    }}
    h1 {{
        font-size: 2rem !important;
    }}
    [data-testid="stMetric"] {{
        min-height: 100px;
        padding: 13px;
    }}
    [data-testid="stMetricValue"] {{
        font-size: 1.25rem !important;
    }}
}}
"""


if night_mode:
    info_bg = "#FFFFFF"
    info_text = "#000000"
    info_border = "#D1D5DB"
else:
    info_bg = "#EAF2FF"
    info_text = "#24416A"
    info_border = "#C8D9F4"

theme_css += f"""
/* Consistent text contrast in both themes */
.stApp,
.stApp p,
.stApp li,
.stApp label,
.stApp span,
.stApp [data-testid="stMarkdownContainer"],
.stApp [data-testid="stMarkdownContainer"] p,
.stApp [data-testid="stMarkdownContainer"] li,
.stApp [data-testid="stWidgetLabel"],
.stApp [data-testid="stWidgetLabel"] p {{
    color: {text_color} !important;
}}

/* Headings */
.stApp h1, .stApp h2, .stApp h3,
.stApp h4, .stApp h5, .stApp h6 {{
    color: {text_color} !important;
}}

/* Captions and helper text */
.stApp [data-testid="stCaptionContainer"],
.stApp [data-testid="stCaptionContainer"] p,
.stApp small {{
    color: {muted_color} !important;
}}

/* Dropdowns, multiselects and input text */
.stApp [data-baseweb="select"],
.stApp [data-baseweb="select"] *,
.stApp [data-baseweb="input"],
.stApp [data-baseweb="input"] *,
.stApp input,
.stApp textarea {{
    color: {text_color} !important;
}}

/* Dropdown menus */
[role="listbox"],
[role="listbox"] *,
[role="option"] {{
    color: {text_color} !important;
    background-color: {option_bg} !important;
}}

[role="option"]:hover,
[role="option"][aria-selected="true"] {{
    background-color: {option_hover_bg} !important;
}}

/* Sidebar labels and text */
[data-testid="stSidebar"],
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span {{
    color: {text_color} !important;
}}

/* Alerts and information panels */
[data-testid="stAlert"] {{
    background: {info_bg} !important;
    border: 1px solid {info_border} !important;
    border-radius: 13px;
}}

[data-testid="stAlert"],
[data-testid="stAlert"] *,
[data-testid="stAlert"] p,
[data-testid="stAlert"] span,
[data-testid="stAlert"] div {{
    color: {info_text} !important;
    opacity: 1 !important;
}}

/* Metric labels and values */
[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] *,
[data-testid="stMetricValue"],
[data-testid="stMetricValue"] * {{
    color: {text_color} !important;
}}

/* Table surrounding text */
[data-testid="stDataFrame"] {{
    border-color: {border_color} !important;
}}

/* CSV download button */
[data-testid="stDownloadButton"] button {{
    background-color: {"#294F78" if night_mode else "#E3EDF8"} !important;
    border: 1px solid {"#456B94" if night_mode else "#C5D7EA"} !important;
    color: {"#FFFFFF" if night_mode else "#294F78"} !important;
    border-radius: 10px !important;
    transition: all 0.2s ease !important;
}}

[data-testid="stDownloadButton"] button *,
[data-testid="stDownloadButton"] button p,
[data-testid="stDownloadButton"] button span {{
    color: {"#FFFFFF" if night_mode else "#294F78"} !important;
    opacity: 1 !important;
}}

[data-testid="stDownloadButton"] button:hover {{
    background-color: {"#355F8C" if night_mode else "#D2E2F2"} !important;
    border-color: {"#7298C2" if night_mode else "#91AECF"} !important;
    transform: translateY(-2px);
    box-shadow: 0 4px 12px rgba(102, 85, 217, 0.16);
}}

[data-testid="stDownloadButton"] button:active {{
    transform: translateY(0);
    box-shadow: none;
}}

/* Toggle label */
[data-testid="stToggle"] label,
[data-testid="stToggle"] p {{
    color: {text_color} !important;
}}
"""

st.markdown(
    "<style>" + theme_css + "</style>",
    unsafe_allow_html=True,
)



@st.cache_data
def load_public_data():
    df = pd.read_csv(DATA_FILE)

    required_columns = {
        "city",
        "hour_band",
        "week_number",
        "week_label",
        "period",
        "experiment_group",
        "orders",
        "total_gmv",
        "total_contribution",
        "on_time_orders",
    }

    missing = required_columns - set(df.columns)

    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")

    return df


def money(value):
    return f"₹{value:,.2f}"


st.title("🌙 Zippto Night Owl")
st.subheader("Night Service Performance & Business Analytics")

st.caption(
    "Business performance dashboard | "
    "Launch period: 28 September – 22 November 2026 | "
    "Delivered orders only"
)

st.markdown(
    """
    <style>
    .public-data-notice,
    .public-data-notice *,
    .public-data-notice p,
    .public-data-notice strong,
    .public-data-notice span {
        color: #000000 !important;
        -webkit-text-fill-color: #000000 !important;
        opacity: 1 !important;
        visibility: visible !important;
        text-shadow: none !important;
        filter: none !important;
    }
    .public-data-notice {
        background: #FFFFFF !important;
        border: 1px solid #D1D5DB;
        border-left: 4px solid #60A5FA;
        border-radius: 12px;
        padding: 14px 18px;
        margin: 12px 0 20px 0;
        font-size: 0.96rem !important;
        font-weight: 700 !important;
        line-height: 1.7;
    }
    </style>
    <div class="public-data-notice">
        <strong>Public data notice</strong>
        <p style="margin: 6px 0 0 0 !important;">
            This public dashboard uses aggregated business data.
            Individual order and customer records are not displayed.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

df = load_public_data()

# Sidebar filters
st.sidebar.header("Dashboard Filters")
st.sidebar.caption("Leave a selection empty to include all values.")

cities = sorted(df["city"].dropna().unique().tolist())
hours = sorted(df["hour_band"].dropna().unique().tolist())
weeks = (
    df[["week_number", "week_label"]]
    .drop_duplicates()
    .sort_values("week_number")
)

groups = sorted(df["experiment_group"].dropna().unique().tolist())

selected_cities = st.sidebar.multiselect("City", cities)
selected_hours = st.sidebar.multiselect("Hour Band", hours)
selected_weeks = st.sidebar.multiselect(
    "Week",
    weeks["week_label"].tolist(),
)
selected_groups = st.sidebar.multiselect("Experiment Group", groups)

filtered = df.copy()

if selected_cities:
    filtered = filtered[filtered["city"].isin(selected_cities)]

if selected_hours:
    filtered = filtered[filtered["hour_band"].isin(selected_hours)]

if selected_weeks:
    filtered = filtered[filtered["week_label"].isin(selected_weeks)]

if selected_groups:
    filtered = filtered[
        filtered["experiment_group"].isin(selected_groups)
    ]

if filtered.empty:
    st.warning("No data matches the selected filters. Change or clear your filters.")
    st.stop()

# Aggregate KPI calculations
total_orders = int(filtered["orders"].sum())
total_gmv = filtered["total_gmv"].sum()
total_contribution = filtered["total_contribution"].sum()
on_time_orders = int(filtered["on_time_orders"].sum())

aov = total_gmv / total_orders
contribution_per_order = total_contribution / total_orders
on_time_rate = on_time_orders / total_orders * 100

st.divider()
st.subheader("Business Performance")

k1, k2, k3, k4, k5 = st.columns(5)

k1.metric("Delivered Orders", f"{total_orders:,}")
k2.metric("Total GMV", money(total_gmv))
k3.metric("Average Order Value", money(aov))
k4.metric("Contribution / Order", money(contribution_per_order))
k5.metric("On-Time Delivery", f"{on_time_rate:.2f}%")

st.caption(
    f"Total contribution after store costs: {money(total_contribution)}"
)

# Period-level comparison
st.divider()
st.subheader("Day vs Night Performance")

period_data = (
    filtered.groupby("period", as_index=False)
    .agg(
        orders=("orders", "sum"),
        total_gmv=("total_gmv", "sum"),
        total_contribution=("total_contribution", "sum"),
        on_time_orders=("on_time_orders", "sum"),
    )
)

period_data["aov"] = (
    period_data["total_gmv"] / period_data["orders"]
)

period_data["contribution_per_order"] = (
    period_data["total_contribution"] / period_data["orders"]
)

period_data["on_time_rate"] = (
    period_data["on_time_orders"] / period_data["orders"] * 100
)

day = period_data[period_data["period"] == "Day"]
night = period_data[period_data["period"] == "Night"]


# Executive Summary
st.divider()
st.subheader("Executive Summary")

if not day.empty and not night.empty:
    day_row = day.iloc[0]
    night_row = night.iloc[0]

    day_margin = day_row["contribution_per_order"]
    night_margin = night_row["contribution_per_order"]

    margin_difference = night_margin - day_margin

    if night_margin < 0:
        recommendation = (
            "Night service is generating negative contribution per order. "
            "Prioritize improving its unit economics before considering expansion."
        )
    elif night_margin < day_margin:
        recommendation = (
            "Night service is contribution-positive but performs below Day. "
            "Investigate the gap before expanding operations."
        )
    else:
        recommendation = (
            "Night service contribution per order is at least as high as Day "
            "in the selected data. Validate consistency across cities and weeks."
        )

    st.markdown(
        f"""
        **Business question:** Is night delivery performing as well as day
        delivery financially?

        **Current finding:** Night contribution per delivered order is
        **{money(night_margin)}**, compared with **{money(day_margin)}**
        during the day.

        **Contribution gap (Night minus Day):**
        **{money(margin_difference)} per order.**

        **Business recommendation:** {recommendation}
        """
    )
else:
    st.info(
        "Select both Day and Night data to see a direct comparison. "
        "The current filters contain only one service period."
    )


if not day.empty and not night.empty:
    day_row = day.iloc[0]
    night_row = night.iloc[0]

    c1, c2 = st.columns(2)

    with c1:
        st.markdown("### ☀️ Day")
        st.metric("Orders", f"{int(day_row['orders']):,}")
        st.metric(
            "Contribution / Order",
            money(day_row["contribution_per_order"]),
        )
        st.metric("On-Time Delivery", f"{day_row['on_time_rate']:.2f}%")

    with c2:
        st.markdown("### 🌙 Night")
        st.metric("Orders", f"{int(night_row['orders']):,}")
        st.metric(
            "Contribution / Order",
            money(night_row["contribution_per_order"]),
        )
        st.metric("On-Time Delivery", f"{night_row['on_time_rate']:.2f}%")

st.dataframe(
    period_data.rename(
        columns={
            "period": "Service Period",
            "orders": "Delivered Orders",
            "total_gmv": "Total GMV",
            "total_contribution": "Total Contribution",
            "aov": "Average Order Value",
            "contribution_per_order": "Contribution / Order",
            "on_time_rate": "On-Time Rate (%)",
            "on_time_orders": "On-Time Orders",
        }
    ).style.format(
        {
            "Total GMV": "₹{:,.2f}",
            "Total Contribution": "₹{:,.2f}",
            "Average Order Value": "₹{:,.2f}",
            "Contribution / Order": "₹{:,.2f}",
            "On-Time Rate (%)": "{:.2f}%",
        }
    ),
    width="stretch",
    hide_index=True,
)

# Day vs Night contribution comparison
st.divider()
st.subheader("Day vs Night Contribution Comparison")
st.caption(
    "Compare contribution margin per delivered order between Day and Night."
)

if not period_data.empty:
    fig_period = px.bar(
        period_data,
        x="period",
        y="contribution_per_order",
        color="period",
        text_auto=".2f",
        color_discrete_map={
            "Day": "#0F766E",
            "Night": "#F97316",
        },
        labels={
            "period": "Service Period",
            "contribution_per_order": "Contribution / Order (?)",
        },
    )

    fig_period.add_hline(
        y=0,
        line_dash="dash",
        line_color="#94A3B8",
    )

    fig_period.update_layout(
        template=plot_template,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="DM Sans", color=plot_font_color),
    )

    if night_mode:
        fig_period.update_xaxes(
            tickfont=dict(color="#FFFFFF"),
            title_font=dict(color="#FFFFFF"),
            showline=True,
            linecolor="#FFFFFF",
            tickcolor="#FFFFFF",
            gridcolor="rgba(255,255,255,0.22)",
        )
        fig_period.update_yaxes(
            tickfont=dict(color="#FFFFFF"),
            title_font=dict(color="#FFFFFF"),
            showline=True,
            linecolor="#FFFFFF",
            tickcolor="#FFFFFF",
            gridcolor="rgba(255,255,255,0.22)",
        )
        fig_period.update_layout(
            legend=dict(
                font=dict(color="#FFFFFF"),
                title_font=dict(color="#FFFFFF"),
            )
        )

    st.plotly_chart(fig_period, width="stretch")
else:
    st.info("No data available for the selected filters.")


# A/B Experiment Analysis
st.divider()
st.subheader("Free Delivery Experiment Analysis")

st.caption(
    "Customer-level experiment results covering all 42,000 assigned users, "
    "including customers who placed zero night orders. "
    "These results are independent of the dashboard filters."
)

st.markdown(
    "**Business question:** Did free delivery increase night-order activity "
    "while maintaining contribution margin?"
)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Night Orders / User",
        "0.7467",
        "+14.86% vs Control"
    )
    st.caption("Control: 0.6501")

with col2:
    st.metric(
        "Night Conversion",
        "21.53%",
        "+0.35 percentage points"
    )
    st.caption("Control: 21.18% | Not statistically significant")

with col3:
    st.metric(
        "Contribution / User",
        "₹-24.58",
        "₹-19.17 vs Control"
    )
    st.caption("Control: ₹-5.41")

with col4:
    st.metric(
        "Average Order Value",
        "₹475.54",
        "+₹1.00 vs Control"
    )
    st.caption("Control: ₹474.54 | No demonstrated improvement")

st.markdown("#### Statistical Evidence")

experiment_evidence = pd.DataFrame(
    [
        {
            "Metric": "Night orders per assigned user",
            "Result": "+14.86% lift",
            "95% Confidence Interval": "0.0680 to 0.1249",
            "P-value": "1.66 × 10⁻¹⁰",
            "Conclusion": "Statistically significant",
        },
        {
            "Metric": "Night conversion",
            "Result": "+0.35 percentage points",
            "95% Confidence Interval": "-0.41 to +1.14 pp",
            "P-value": "0.3773",
            "Conclusion": "Not statistically significant",
        },
        {
            "Metric": "Contribution per assigned user",
            "Result": "₹-19.17 difference",
            "95% Confidence Interval": "₹-20.51 to ₹-17.89",
            "P-value": "4.88 × 10⁻¹⁴",
            "Conclusion": "Lower in free-delivery group",
        },
    ]
)

st.dataframe(
    experiment_evidence,
    hide_index=True,
    width="stretch",
)

st.markdown("#### Business Interpretation")

st.warning(
    "Free delivery increased night-order frequency, but the free-delivery "
    "group generated ₹19.17 lower contribution per assigned user. "
    "Higher order frequency did not translate into better contribution economics."
)

st.markdown(
    """
    **Recommendation:** Do not introduce blanket free delivery for night
    service based on order growth alone. Evaluate targeted promotions using
    customer-level contribution margin and monitor whether the frequency
    improvement is sustained.

    **Statistical note:** A p-value below 0.05 is commonly treated as
    statistically significant. Conversion did not meet this threshold.
    The AOV confidence interval also crosses zero, so its observed difference
    should not be treated as a demonstrated improvement.
    """
)


# Weekly trend
st.divider()
st.subheader("Weekly Order Trend")

weekly = (
    filtered.groupby(
        ["week_number", "week_label", "period"],
        as_index=False,
    )
    .agg(orders=("orders", "sum"))
    .sort_values("week_number")
)

fig_weekly = px.line(
    weekly,
    x="week_label",
    y="orders",
    color="period",
    markers=True,
    labels={
        "week_label": "Launch Week",
        "orders": "Delivered Orders",
        "period": "Service Period",
    },
)

fig_weekly.update_layout(
    template=plot_template,
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="DM Sans", color=plot_font_color),
    xaxis_title="Launch Week",
    yaxis_title="Delivered Orders",
    hovermode="x unified",
)

if night_mode:
    fig_weekly.update_xaxes(
        tickfont=dict(color="#FFFFFF"),
        title_font=dict(color="#FFFFFF"),
        showline=True,
        linecolor="#FFFFFF",
        tickcolor="#FFFFFF",
        gridcolor="rgba(255,255,255,0.22)",
    )
    fig_weekly.update_yaxes(
        tickfont=dict(color="#FFFFFF"),
        title_font=dict(color="#FFFFFF"),
        showline=True,
        linecolor="#FFFFFF",
        tickcolor="#FFFFFF",
        gridcolor="rgba(255,255,255,0.22)",
    )
    fig_weekly.update_layout(
        legend=dict(font=dict(color="#FFFFFF"), title_font=dict(color="#FFFFFF"))
    )

st.plotly_chart(fig_weekly, width="stretch")

# City-wise contribution
st.divider()
st.subheader("City-wise Contribution Performance")

city_data = (
    filtered.groupby(["city", "period"], as_index=False)
    .agg(
        orders=("orders", "sum"),
        total_contribution=("total_contribution", "sum"),
    )
)

city_data["contribution_per_order"] = (
    city_data["total_contribution"] / city_data["orders"]
)

# Dynamic Business Insights
st.divider()
st.subheader("Dynamic Business Insights")

if city_data.empty:
    st.info("No city-level data available for the selected filters.")

else:
    for service_period in ["Day", "Night"]:

        period_cities = city_data[
            city_data["period"] == service_period
        ].copy()

        if period_cities.empty:
            continue

        st.markdown(f"**{service_period} Service**")

        if len(period_cities) == 1:
            city = period_cities.iloc[0]

            st.markdown(
                f"- **{city['city']}** is the only city in the "
                f"current selection, with contribution per order of "
                f"**{money(city['contribution_per_order'])}**."
            )

        else:
            best_city = period_cities.loc[
                period_cities["contribution_per_order"].idxmax()
            ]

            lowest_city = period_cities.loc[
                period_cities["contribution_per_order"].idxmin()
            ]

            st.markdown(
                f"- **Highest contribution per order:** "
                f"{best_city['city']} "
                f"({money(best_city['contribution_per_order'])})."
            )

            st.markdown(
                f"- **Lowest contribution per order:** "
                f"{lowest_city['city']} "
                f"({money(lowest_city['contribution_per_order'])})."
            )

        st.caption(
            "Insights are based on the currently selected filters "
            "and aggregated delivered-order data."
        )

# City Profitability Ranking
st.divider()
st.subheader("City Profitability Ranking")

ranking_data = city_data.copy()

# Rank cities separately for Day and Night
ranking_data["Rank"] = (
    ranking_data.groupby("period")["contribution_per_order"]
    .rank(method="dense", ascending=False)
    .astype(int)
)

# Identify profitability status
ranking_data["Profitability Status"] = ranking_data[
    "contribution_per_order"
].apply(
    lambda value: (
        "Positive" if value > 0
        else "Break-even" if value == 0
        else "Negative"
    )
)

# Sort cities within each service period
ranking_data = ranking_data.sort_values(
    ["period", "Rank"]
)

# Prepare readable table
ranking_table = ranking_data[
    [
        "Rank",
        "city",
        "period",
        "orders",
        "total_contribution",
        "contribution_per_order",
        "Profitability Status",
    ]
].rename(
    columns={
        "Rank": "City Rank",
        "city": "City",
        "period": "Service Period",
        "orders": "Delivered Orders",
        "total_contribution": "Total Contribution",
        "contribution_per_order": "Contribution / Order",
    }
)

st.dataframe(
    ranking_table.style.format(
        {
            "Total Contribution": "₹{:,.2f}",
            "Contribution / Order": "₹{:,.2f}",
        }
    ),
    hide_index=True,
    width="stretch",
)

fig_city = px.bar(
    city_data,
    x="city",
    y="contribution_per_order",
    color="period",
    barmode="group",
    text_auto=".2f",
    labels={
        "city": "City",
        "contribution_per_order": "Contribution / Order (₹)",
        "period": "Service Period",
    },
)

fig_city.update_layout(
    template=plot_template,
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="DM Sans", color=plot_font_color),
)
fig_city.add_hline(y=0, line_dash="dash", line_color="#94A3B8")

if night_mode:
    fig_city.update_xaxes(
        tickfont=dict(color="#FFFFFF"),
        title_font=dict(color="#FFFFFF"),
        showline=True,
        linecolor="#FFFFFF",
        tickcolor="#FFFFFF",
        gridcolor="rgba(255,255,255,0.22)",
    )
    fig_city.update_yaxes(
        tickfont=dict(color="#FFFFFF"),
        title_font=dict(color="#FFFFFF"),
        showline=True,
        linecolor="#FFFFFF",
        tickcolor="#FFFFFF",
        gridcolor="rgba(255,255,255,0.22)",
    )
    fig_city.update_layout(
        legend=dict(font=dict(color="#FFFFFF"), title_font=dict(color="#FFFFFF"))
    )

st.plotly_chart(fig_city, width="stretch")


# Management Decision and Action Plan
st.divider()
st.subheader("Management Decision & Action Plan")

st.warning(
    "**Overall decision: Do not expand night operations or introduce "
    "blanket free delivery until contribution economics improve.**"
)

st.markdown("#### 1. City-level priorities")

st.markdown(
    """
    - **Hyderabad:** Lowest night contribution per order. Prioritise
      investigation of operating costs and delivery economics.
    - **Gurugram:** Largest total night contribution loss. Investigate
      the overall cost impact.
    - **Mumbai and Bengaluru:** Monitor performance and identify
      opportunities to improve contribution.
    """
)

st.markdown("#### 2. Promotion strategy")

st.markdown(
    """
    Free delivery increased night-order frequency by 14.86%, but
    contribution per assigned user was ₹19.17 lower than Control.

    Avoid blanket promotional expansion. Evaluate targeted offers
    using customer-level contribution margin.
    """
)

st.markdown("#### 3. Recommended next steps")

st.markdown(
    """
    1. Investigate night operating costs, especially in Hyderabad and Gurugram.
    2. Identify opportunities to improve contribution per delivered order.
    3. Test targeted promotions rather than blanket free delivery.
    4. Monitor order frequency, conversion and contribution together.
    5. Reassess expansion only after sustainable unit economics improve.
    """
)

st.caption(
    "Management recommendations are based on the eight-week post-launch "
    "analysis and the customer-level free-delivery experiment."
)


# Aggregated data explorer
st.divider()
st.subheader("Aggregated Data Explorer")
st.caption(
    "Explore business performance by city, hour band, week, service period "
    "and experiment group. No individual order records are included."
)

explorer = filtered.copy()

explorer["contribution_per_order"] = (
    explorer["total_contribution"] / explorer["orders"]
)

explorer["on_time_rate"] = (
    explorer["on_time_orders"] / explorer["orders"] * 100
)

explorer = explorer[
    [
        "city",
        "hour_band",
        "week_label",
        "period",
        "experiment_group",
        "orders",
        "total_gmv",
        "total_contribution",
        "contribution_per_order",
        "on_time_rate",
    ]
].rename(
    columns={
        "city": "City",
        "hour_band": "Hour Band",
        "week_label": "Week",
        "period": "Service Period",
        "experiment_group": "Experiment Group",
        "orders": "Delivered Orders",
        "total_gmv": "Total GMV",
        "total_contribution": "Total Contribution",
        "contribution_per_order": "Contribution / Order",
        "on_time_rate": "On-Time Rate (%)",
    }
)

st.dataframe(
    explorer.style.format(
        {
            "Total GMV": "₹{:,.2f}",
            "Total Contribution": "₹{:,.2f}",
            "Contribution / Order": "₹{:,.2f}",
            "On-Time Rate (%)": "{:.2f}%",
        }
    ),
    width="stretch",
    hide_index=True,
)

st.download_button(
    label="Download Aggregated Data (CSV)",
    data=explorer.to_csv(index=False).encode("utf-8-sig"),
    file_name="zippto_filtered_aggregated_data.csv",
    mime="text/csv",
)

st.caption(
    f"Showing {len(explorer):,} aggregated groups | "
    f"{total_orders:,} delivered orders represented by current filters."
)

st.divider()
st.caption(
    "Zippto Night Owl | Data Analytics Project | "
    "Contribution margin is calculated after applicable store costs."
)

