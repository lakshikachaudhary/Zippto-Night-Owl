
import streamlit as st
import pandas as pd
import plotly.express as px

from data_loader import load_dashboard_data


# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Zippto Night Owl | Business Dashboard",
    page_icon="🌙",
    layout="wide"
)


# --------------------------------------------------
# PROFESSIONAL DASHBOARD STYLING
# --------------------------------------------------

st.markdown("""
<style>

/* Main application background */
.stApp {
    background-color: #F4F7FC;
    color: #17233C;
}

/* Main content spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1500px;
}

/* Main title */
h1 {
    color: #14213D !important;
    font-size: 2.35rem !important;
    font-weight: 750 !important;
    letter-spacing: -1px;
}

/* Section headings */
h2, h3 {
    color: #203354 !important;
    font-weight: 650 !important;
}

/* Supporting text */
p, label, .stCaption {
    color: #64748B;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #14213D;
}

[data-testid="stSidebar"] * {
    color: #F1F5F9;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2 {
    color: #FFFFFF !important;
}

/* Sidebar multiselect fields */
[data-testid="stSidebar"] [data-baseweb="select"] {
    background-color: #FFFFFF;
    border-radius: 8px;
}

[data-testid="stSidebar"] [data-baseweb="select"] * {
    color: #17233C;
}

/* KPI metric cards */
[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 13px;
    padding: 19px 20px;
    box-shadow: 0 3px 12px rgba(15, 23, 42, 0.045);
    min-height: 115px;
}

/* KPI labels */
[data-testid="stMetricLabel"] {
    color: #64748B !important;
    font-size: 0.88rem !important;
    font-weight: 600 !important;
}

/* KPI values */
[data-testid="stMetricValue"] {
    color: #14213D !important;
    font-size: 1.65rem !important;
    font-weight: 750 !important;
}

/* Dividers */
hr {
    border-color: #E2E8F0;
    margin-top: 1.5rem;
    margin-bottom: 1.5rem;
}

/* Chart containers */
[data-testid="stPlotlyChart"] {
    background-color: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 13px;
    padding: 10px;
    box-shadow: 0 3px 12px rgba(15, 23, 42, 0.035);
}

/* Data tables */
[data-testid="stDataFrame"] {
    background-color: #FFFFFF;
    border: 1px solid #E2E8F0;
    border-radius: 12px;
    overflow: hidden;
}

/* Multiselect labels */
.stMultiSelect label {
    font-weight: 600;
}

/* Footer */
.dashboard-footer {
    text-align: center;
    color: #94A3B8;
    font-size: 0.82rem;
    padding: 18px 0;
}

/* Responsive layout */
@media (max-width: 768px) {
    .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
    }

    h1 {
        font-size: 1.8rem !important;
    }

    [data-testid="stMetricValue"] {
        font-size: 1.3rem !important;
    }
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# 2. LOAD DATA
# --------------------------------------------------

@st.cache_data
def get_data():
    return load_dashboard_data()


df = get_data()


# --------------------------------------------------
# 3. DASHBOARD HEADER
# --------------------------------------------------

st.title("🌙 Zippto Night Owl")
st.subheader("Night Service Performance & Business Analytics")

st.caption(
    "Business performance dashboard | "
    "Launch period: 28 September – 22 November 2026 | "
    "Delivered orders only"
)

st.caption(
    "Contribution margin = net revenue (22% of GMV after "
    "discounts + delivery fee) minus rider and packaging costs "
    "and allocated night-store costs."
)

st.divider()



# --------------------------------------------------
# 4. CLEAN SIDEBAR FILTERS
# --------------------------------------------------

st.sidebar.title("Dashboard Filters")

st.sidebar.caption(
    "Choose filters to explore business performance. "
    "Leave a selection empty to include all values."
)

selected_cities = st.sidebar.multiselect(
    "City",
    options=sorted(df["city"].unique()),
    default=[],
    placeholder="All cities"
)

selected_periods = st.sidebar.multiselect(
    "Hour Band",
    options=sorted(df["hour_band"].unique()),
    default=[],
    placeholder="All hour bands"
)

week_options = (
    df[["week_number", "week_label"]]
    .drop_duplicates()
    .sort_values("week_number")
)

selected_weeks = st.sidebar.multiselect(
    "Week",
    options=week_options["week_label"].tolist(),
    default=[],
    placeholder="All weeks"
)

selected_groups = st.sidebar.multiselect(
    "Experiment Group",
    options=sorted(df["experiment_group"].unique()),
    default=[],
    placeholder="All experiment groups"
)




# --------------------------------------------------
# APPLY DASHBOARD FILTERS
# --------------------------------------------------

# Return a Boolean mask for each filter.
# If no selection is made, include every row.

city_mask = (
    df["city"].isin(selected_cities)
    if selected_cities
    else pd.Series(True, index=df.index)
)

period_mask = (
    df["hour_band"].isin(selected_periods)
    if selected_periods
    else pd.Series(True, index=df.index)
)

week_mask = (
    df["week_label"].isin(selected_weeks)
    if selected_weeks
    else pd.Series(True, index=df.index)
)

group_mask = (
    df["experiment_group"].isin(selected_groups)
    if selected_groups
    else pd.Series(True, index=df.index)
)

# Combine all four filters
filtered_df = df[
    city_mask
    & period_mask
    & week_mask
    & group_mask
].copy()


# Stop if no matching orders exist
if filtered_df.empty:
    st.warning(
        "No orders found for the selected filters. "
        "Please change your selections."
    )
    st.stop()


# --------------------------------------------------
# 6. CALCULATE KPI METRICS
# --------------------------------------------------

total_orders = len(filtered_df)

total_gmv = filtered_df["gmv"].sum()

average_order_value = (
    total_gmv / total_orders
    if total_orders > 0
    else 0
)

total_contribution = (
    filtered_df["contribution_after_store_cost"].sum()
)

margin_per_order = (
    total_contribution / total_orders
    if total_orders > 0
    else 0
)

customer_order_counts = (
    filtered_df.groupby("customer_id")["order_id"].count()
)

total_customers = len(customer_order_counts)

repeat_customers = (
    customer_order_counts[customer_order_counts >= 2].count()
)

repeat_rate = (
    repeat_customers / total_customers * 100
    if total_customers > 0
    else 0
)

on_time_orders = (
    filtered_df["delivered_minutes"]
    <= filtered_df["promised_minutes"]
).sum()

on_time_rate = (
    on_time_orders / total_orders * 100
    if total_orders > 0
    else 0
)


# --------------------------------------------------
# 7. DISPLAY KPI CARDS
# --------------------------------------------------

st.subheader("Business Performance Overview")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Delivered Orders",
    f"{total_orders:,}"
)

col2.metric(
    "Total GMV",
    f"₹{total_gmv:,.0f}"
)

col3.metric(
    "Average Order Value",
    f"₹{average_order_value:,.2f}"
)

col4, col5, col6 = st.columns(3)

col4.metric(
    "Contribution Margin / Order",
    f"₹{margin_per_order:,.2f}"
)

col5.metric(
    "Repeat Rate (Selected Period)",
    f"{repeat_rate:.2f}%"
)


col6.metric(
    "On-Time Delivery",
    f"{on_time_rate:.2f}%"
)

st.caption(
    "Repeat rate = customers with 2 or more delivered orders "
    "in the selected data divided by customers with at least "
    "1 delivered order in the selected data."
)

# --------------------------------------------------
# KEY BUSINESS INSIGHTS
# --------------------------------------------------

st.divider()

st.subheader("Key Business Insights")

st.caption(
    "Automatically generated observations based on the selected filters."
)

night_data = filtered_df[
    filtered_df["period"] == "Night"
]

day_data = filtered_df[
    filtered_df["period"] == "Day"
]

insight_col1, insight_col2 = st.columns(2)

with insight_col1:

    st.markdown("#### 🌙 Night Service")

    if not night_data.empty:

        night_margin = (
            night_data["contribution_after_store_cost"].mean()
        )

        night_orders = len(night_data)

        night_gmv = night_data["gmv"].sum()

        st.metric(
            "Night Orders",
            f"{night_orders:,}"
        )

        st.metric(
            "Night Contribution Margin / Order",
            f"₹{night_margin:,.2f}"
        )

        st.caption(
            f"Night GMV generated: ₹{night_gmv:,.2f}"
        )

        if night_margin < 0:
            st.warning(
                "Night service is operating at a negative "
                "contribution margin after allocated store costs."
            )
        else:
            st.success(
                "Night service is generating a positive "
                "contribution margin after allocated store costs."
            )

    else:
        st.info(
            "No night orders are included in the current selection."
        )


with insight_col2:

    st.markdown("#### ☀️ Day Service")

    if not day_data.empty:

        day_margin = (
            day_data["contribution_after_store_cost"].mean()
        )

        day_orders = len(day_data)

        day_gmv = day_data["gmv"].sum()

        st.metric(
            "Day Orders",
            f"{day_orders:,}"
        )

        st.metric(
            "Day Contribution Margin / Order",
            f"₹{day_margin:,.2f}"
        )

        st.caption(
            f"Day GMV generated: ₹{day_gmv:,.2f}"
        )

        if day_margin < 0:
            st.warning(
                "Day service is operating at a negative "
                "contribution margin."
            )
        else:
            st.success(
                "Day service is generating a positive "
                "contribution margin."
            )

    else:
        st.info(
            "No day orders are included in the current selection."
        )


# City with the weakest night contribution margin
if not night_data.empty:

    night_city_insights = (
        night_data
        .groupby("city")["contribution_after_store_cost"]
        .mean()
        .sort_values()
    )

    worst_city = night_city_insights.index[0]
    worst_margin = night_city_insights.iloc[0]

    st.markdown("#### City requiring attention")

    st.warning(
        f"{worst_city} has the lowest night contribution margin "
        f"among the currently selected cities: ₹{worst_margin:.2f} "
        "per order."
    )


st.divider()

# --------------------------------------------------
# 8. WEEKLY ORDER TREND
# --------------------------------------------------

st.subheader("Weekly Order Trend")

weekly_data = (
    filtered_df
    .groupby(["week_number", "week_label", "period"])
    .size()
    .reset_index(name="orders")
    .sort_values("week_number")
)

fig_weekly = px.line(
    weekly_data,
    x="week_label",
    y="orders",
    color="period",
    markers=True,
    template="plotly_white",
    color_discrete_map={
        "Day": "#0F766E",
        "Night": "#F97316"
    },
    title="Weekly Delivered Orders: Day vs Night",
    labels={
        "week_label": "Launch Week",
        "orders": "Delivered Orders",
        "period": "Service Period"
    }
)

fig_weekly.update_layout(
    xaxis_title="Launch Week",
    yaxis_title="Number of Orders",
    legend_title="Service Period",
    hovermode="x unified"
)

# New styling
fig_weekly.update_layout(
    legend=dict(
        orientation="h",
        yanchor="bottom",
        y=-0.30,
        xanchor="center",
        x=0.5
    ),
    margin=dict(l=20, r=20, t=65, b=90),
    font=dict(
        family="Arial",
        color="#334155"
    )
)

st.plotly_chart(fig_weekly, width="stretch")

# --------------------------------------------------
# 9. CITY-WISE CONTRIBUTION MARGIN
# --------------------------------------------------

st.subheader("City-Wise Contribution Margin")

city_data = (
    filtered_df
    .groupby(["city", "period"])
    .agg(
        total_orders=("order_id", "count"),
        total_contribution=(
            "contribution_after_store_cost",
            "sum"
        )
    )
    .reset_index()
)

city_data["margin_per_order"] = (
    city_data["total_contribution"]
    / city_data["total_orders"]
)

fig_city = px.bar(
    city_data,
    x="city",
    y="margin_per_order",
    color="period",
    barmode="group",
    template="plotly_white",
    color_discrete_map={
        "Day": "#0F766E",
        "Night": "#F97316"
    },
    title="Contribution Margin per Order by City",
    labels={
        "city": "City",
        "margin_per_order": "Margin per Order (₹)",
        "period": "Service Period"
    }
)

fig_city.add_hline(
    y=0,
    line_dash="dash",
    line_color="gray"
)

# Chart styling
fig_city.update_layout(
    legend=dict(
        orientation="h",
        yanchor="bottom",
        y=-0.30,
        xanchor="center",
        x=0.5
    ),
    margin=dict(l=20, r=20, t=65, b=90),
    font=dict(
        family="Arial",
        color="#334155"
    )
)

st.plotly_chart(fig_city, width="stretch")


# --------------------------------------------------
# 10. DAY VS NIGHT COMPARISON
# --------------------------------------------------

st.subheader("Day vs Night Performance")

period_data = (
    filtered_df
    .groupby("period")
    .agg(
        orders=("order_id", "count"),
        total_gmv=("gmv", "sum"),
        total_contribution=(
            "contribution_after_store_cost",
            "sum"
        )
    )
    .reset_index()
)

period_data["aov"] = (
    period_data["total_gmv"] / period_data["orders"]
)

period_data["margin_per_order"] = (
    period_data["total_contribution"] / period_data["orders"]
)

fig_period = px.bar(
    period_data,
    x="period",
    y="margin_per_order",
    color="period",
    template="plotly_white",
    color_discrete_map={
        "Day": "#0F766E",
        "Night": "#F97316"
    },
    title="Day vs Night Contribution Margin per Order",
    labels={
        "period": "Service Period",
        "margin_per_order": "Margin per Order (₹)"
    },
    text_auto=".2f"
)

fig_period.add_hline(
    y=0,
    line_dash="dash",
    line_color="gray"
)

# Chart styling
fig_period.update_layout(
    legend=dict(
        orientation="h",
        yanchor="bottom",
        y=-0.30,
        xanchor="center",
        x=0.5
    ),
    margin=dict(l=20, r=20, t=65, b=90),
    font=dict(
        family="Arial",
        color="#334155"
    )
)

st.plotly_chart(fig_period, width="stretch")

# --------------------------------------------------
# 11. SUMMARY TABLE
# --------------------------------------------------

st.subheader("Day and Night Summary")

summary_table = period_data[
    [
        "period",
        "orders",
        "total_gmv",
        "aov",
        "margin_per_order"
    ]
].copy()

summary_table.columns = [
    "Period",
    "Delivered Orders",
    "GMV (₹)",
    "AOV (₹)",
    "Margin per Order (₹)"
]

st.dataframe(
    summary_table,
    hide_index=True,
    width="stretch"
)


# --------------------------------------------------
# 12. ORDER-LEVEL DRILL-DOWN
# --------------------------------------------------

st.divider()

st.subheader("Order-Level Data Explorer")

st.caption(
    "Explore individual delivered orders based on the selected filters."
)

display_columns = [
    "order_id",
    "customer_id",
    "city",
    "created_at_ist",
    "period",
    "hour_band",
    "experiment_group",
    "gmv",
    "discount",
    "delivery_fee",
    "contribution_after_store_cost"
]

st.dataframe(
    filtered_df[display_columns].sort_values(
        "created_at_ist",
        ascending=False
    ),
    hide_index=True,
    width="stretch"
)


# --------------------------------------------------
# DOWNLOAD FILTERED ORDER DATA
# --------------------------------------------------

st.download_button(
    label="⬇️ Download Filtered Orders (CSV)",
    data=filtered_df[display_columns].to_csv(
        index=False
    ).encode("utf-8"),
    file_name="zippto_filtered_orders.csv",
    mime="text/csv",
    help="Download the orders currently displayed after applying filters."
)


st.caption(
    f"Showing {len(filtered_df):,} orders after applying dashboard filters."
)

st.divider()

st.caption(
    "Zippto Night Owl | Data Analysis & Business Decision Support"
)
