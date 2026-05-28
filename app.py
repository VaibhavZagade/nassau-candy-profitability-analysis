"""
==============================================================================
NASSAU CANDY DISTRIBUTOR - PROFITABILITY ANALYSIS DASHBOARD (Streamlit App)
==============================================================================
Author: Vaibhav Zagade

WHAT THIS APP DOES:
This is an interactive web dashboard that analyzes the profitability of a
candy distributor. It has 4 dashboard modules and 4 interactive filters,
exactly as required.

HOW TO RUN (read the bottom of this file for full steps):
    1. pip install streamlit pandas plotly
    2. streamlit run app.py
==============================================================================
"""

# ----------------------------------------------------------------------------
# STEP 1: IMPORT THE LIBRARIES WE NEED
# ----------------------------------------------------------------------------
import streamlit as st          # the tool that builds the web app
import pandas as pd             # for handling the data (tables)
import plotly.express as px     # for interactive charts


# ----------------------------------------------------------------------------
# STEP 2: PAGE SETUP (title, layout)
# ----------------------------------------------------------------------------
# This sets the browser tab title and makes the app use the full screen width.
st.set_page_config(
    page_title="Nassau Candy Profitability Dashboard",
    page_icon="🍫",
    layout="wide"
)


# ----------------------------------------------------------------------------
# STEP 3: LOAD AND PREPARE THE DATA
# ----------------------------------------------------------------------------
# The @st.cache_data line tells Streamlit to load the data only ONCE
# (so the app is fast and doesn't reload the file on every click).
@st.cache_data
def load_data():
    # Read the CSV file
    df = pd.read_csv("Nassau Candy Distributor.csv")

    # Convert 'Order Date' from text to a real date.
    # Our dates look like "03-01-2024" which is Day-Month-Year, so dayfirst=True.
    df["Order Date"] = pd.to_datetime(df["Order Date"], dayfirst=True, errors="coerce")

    # Clean any hidden spaces in text columns (defensive cleaning).
    for col in ["Division", "Region", "Product Name"]:
        df[col] = df[col].astype(str).str.strip()

    return df


# Actually call the function to get our data
df = load_data()


# ----------------------------------------------------------------------------
# STEP 4: THE TITLE AT THE TOP OF THE APP
# ----------------------------------------------------------------------------
st.title("🍫 Nassau Candy Distributor — Profitability Dashboard")
st.markdown(
    "An interactive analysis of product and division profitability. "
    "Use the filters on the left to explore the data."
)


# ----------------------------------------------------------------------------
# STEP 5: THE SIDEBAR FILTERS (the 4 User Capabilities they asked for)
# ----------------------------------------------------------------------------
# st.sidebar puts these controls in a panel on the LEFT side of the app.
st.sidebar.header("🔎 Filters")

# --- FILTER 1: Date range selector ---
# Find the earliest and latest dates in the data to set the slider limits.
min_date = df["Order Date"].min()
max_date = df["Order Date"].max()

date_range = st.sidebar.date_input(
    "Date Range",
    value=(min_date, max_date),   # default = full range
    min_value=min_date,
    max_value=max_date
)

# --- FILTER 2: Division filter ---
# A multiselect lets the user pick one or more divisions.
all_divisions = sorted(df["Division"].unique())
selected_divisions = st.sidebar.multiselect(
    "Division",
    options=all_divisions,
    default=all_divisions          # default = all selected
)

# --- FILTER 3: Margin threshold slider ---
# Lets the user show only products with margin >= the chosen value.
margin_threshold = st.sidebar.slider(
    "Minimum Gross Margin %",
    min_value=0,
    max_value=100,
    value=0                        # default = 0 (show everything)
)

# --- FILTER 4: Product search ---
# A text box to search for a product by name.
search_text = st.sidebar.text_input("Search Product Name", value="")


# ----------------------------------------------------------------------------
# STEP 6: APPLY THE FILTERS TO THE DATA
# ----------------------------------------------------------------------------
# We start with the full data and narrow it down based on the filters.
filtered = df.copy()

# Apply date filter (only if the user picked a start AND end date)
if len(date_range) == 2:
    start_date = pd.to_datetime(date_range[0])
    end_date = pd.to_datetime(date_range[1])
    filtered = filtered[
        (filtered["Order Date"] >= start_date) &
        (filtered["Order Date"] <= end_date)
    ]

# Apply division filter
if selected_divisions:
    filtered = filtered[filtered["Division"].isin(selected_divisions)]

# Apply product search filter (case-insensitive "contains")
if search_text:
    filtered = filtered[
        filtered["Product Name"].str.contains(search_text, case=False, na=False)
    ]

# Safety check: if filters removed everything, show a message and stop.
if filtered.empty:
    st.warning("No data matches your filters. Try widening them.")
    st.stop()


# ----------------------------------------------------------------------------
# STEP 7: A HELPER FUNCTION TO BUILD A PRODUCT-LEVEL SUMMARY TABLE
# ----------------------------------------------------------------------------
# This groups the rows by product and calculates the key metrics for each.
def product_summary(data):
    summary = data.groupby("Product Name").agg(
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Gross Profit", "sum"),
        Total_Cost=("Cost", "sum"),
        Total_Units=("Units", "sum")
    ).reset_index()

    # Calculate Gross Margin % = Profit / Sales * 100
    summary["Gross_Margin_%"] = (summary["Total_Profit"] / summary["Total_Sales"] * 100).round(2)

    # Calculate Profit per Unit = Profit / Units
    summary["Profit_per_Unit"] = (summary["Total_Profit"] / summary["Total_Units"]).round(2)

    return summary


# Build the product summary using the FILTERED data
prod = product_summary(filtered)

# Apply the MARGIN THRESHOLD filter (only products above the chosen margin)
prod = prod[prod["Gross_Margin_%"] >= margin_threshold]

if prod.empty:
    st.warning("No products meet the margin threshold. Lower the slider.")
    st.stop()


# ----------------------------------------------------------------------------
# STEP 8: TOP KPI CARDS (quick summary numbers)
# ----------------------------------------------------------------------------
# st.columns creates side-by-side boxes. We put one metric in each.
total_sales = filtered["Sales"].sum()
total_profit = filtered["Gross Profit"].sum()
overall_margin = (total_profit / total_sales * 100) if total_sales else 0
total_units = filtered["Units"].sum()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Sales", f"${total_sales:,.0f}")
col2.metric("Total Profit", f"${total_profit:,.0f}")
col3.metric("Gross Margin %", f"{overall_margin:.2f}%")
col4.metric("Total Units", f"{total_units:,.0f}")

st.markdown("---")  # a horizontal divider line


# ----------------------------------------------------------------------------
# STEP 9: ORGANIZE THE 4 MODULES INTO TABS
# ----------------------------------------------------------------------------
# Tabs keep the app clean — the user clicks a tab to see each module.
tab1, tab2, tab3, tab4 = st.tabs([
    "📊 Product Profitability",
    "🏢 Division Performance",
    "💰 Cost vs Margin",
    "📈 Profit Concentration"
])


# ============================================================================
# MODULE 1: PRODUCT PROFITABILITY OVERVIEW
# ============================================================================
with tab1:
    st.subheader("Product Profitability Overview")

    # --- Margin leaderboard (products ranked by margin) ---
    st.markdown("**Product-Level Margin Leaderboard**")
    leaderboard = prod.sort_values("Gross_Margin_%", ascending=False)

    # Bar chart of margin by product
    fig_margin = px.bar(
        leaderboard,
        x="Gross_Margin_%",
        y="Product Name",
        orientation="h",                 # horizontal bars (long names fit better)
        color="Gross_Margin_%",
        color_continuous_scale="RdYlGn", # red (low) to green (high)
        title="Gross Margin % by Product"
    )
    fig_margin.update_layout(yaxis={"categoryorder": "total ascending"})
    st.plotly_chart(fig_margin, use_container_width=True)

    # Show the leaderboard as a table too
    st.dataframe(
        leaderboard[["Product Name", "Total_Sales", "Total_Profit",
                     "Gross_Margin_%", "Profit_per_Unit"]],
        use_container_width=True
    )

    # --- Profit contribution chart ---
    st.markdown("**Profit Contribution by Product**")
    fig_profit = px.bar(
        prod.sort_values("Total_Profit", ascending=False),
        x="Product Name",
        y="Total_Profit",
        color="Total_Profit",
        color_continuous_scale="Blues",
        title="Total Profit by Product"
    )
    st.plotly_chart(fig_profit, use_container_width=True)


# ============================================================================
# MODULE 2: DIVISION PERFORMANCE DASHBOARD
# ============================================================================
with tab2:
    st.subheader("Division Performance Dashboard")

    # Build a division-level summary
    div = filtered.groupby("Division").agg(
        Total_Sales=("Sales", "sum"),
        Total_Profit=("Gross Profit", "sum")
    ).reset_index()
    div["Gross_Margin_%"] = (div["Total_Profit"] / div["Total_Sales"] * 100).round(2)

    # --- Revenue vs Profit comparison ---
    st.markdown("**Revenue vs Profit by Division**")
    # Reshape data so we can show Sales and Profit as grouped bars
    div_melted = div.melt(
        id_vars="Division",
        value_vars=["Total_Sales", "Total_Profit"],
        var_name="Metric",
        value_name="Amount"
    )
    fig_rev = px.bar(
        div_melted,
        x="Division",
        y="Amount",
        color="Metric",
        barmode="group",                 # side-by-side bars
        title="Revenue vs Profit Comparison"
    )
    st.plotly_chart(fig_rev, use_container_width=True)

    # --- Margin distribution by division ---
    st.markdown("**Margin % by Division**")
    fig_div_margin = px.bar(
        div,
        x="Division",
        y="Gross_Margin_%",
        color="Division",
        title="Gross Margin % by Division"
    )
    st.plotly_chart(fig_div_margin, use_container_width=True)


# ============================================================================
# MODULE 3: COST vs MARGIN DIAGNOSTICS
# ============================================================================
with tab3:
    st.subheader("Cost vs Margin Diagnostics")

    # --- Cost-Sales scatter plot ---
    st.markdown("**Cost vs Sales (each dot = one product)**")
    fig_scatter = px.scatter(
        prod,
        x="Total_Cost",
        y="Total_Sales",
        size="Total_Profit",             # bigger dot = more profit
        color="Gross_Margin_%",
        color_continuous_scale="RdYlGn",
        hover_name="Product Name",       # show product name on hover
        title="Cost vs Sales by Product"
    )
    st.plotly_chart(fig_scatter, use_container_width=True)

    # --- Margin risk flags ---
    # Flag products with low margin as "risky".
    st.markdown("**Margin Risk Flags**")
    st.caption("Products with margin below 50% are flagged as higher risk.")

    risk = prod.copy()
    # Create a flag column based on margin level
    def flag(margin):
        if margin < 50:
            return "🔴 High Risk"
        elif margin < 65:
            return "🟡 Medium"
        else:
            return "🟢 Healthy"
    risk["Risk_Flag"] = risk["Gross_Margin_%"].apply(flag)

    st.dataframe(
        risk[["Product Name", "Total_Sales", "Gross_Margin_%", "Risk_Flag"]]
        .sort_values("Gross_Margin_%"),
        use_container_width=True
    )


# ============================================================================
# MODULE 4: PROFIT CONCENTRATION ANALYSIS (Pareto)
# ============================================================================
with tab4:
    st.subheader("Profit Concentration Analysis")

    # --- Build the Pareto data ---
    # Sort products by profit (highest first)
    pareto = prod.sort_values("Total_Profit", ascending=False).copy()
    # Running (cumulative) total of profit
    pareto["Cumulative_Profit"] = pareto["Total_Profit"].cumsum()
    # Grand total of profit
    grand_total = pareto["Total_Profit"].sum()
    # Cumulative profit as a percentage of the total
    pareto["Cumulative_Profit_%"] = (pareto["Cumulative_Profit"] / grand_total * 100).round(2)

    # --- Pareto chart (bars = profit, line = cumulative %) ---
    st.markdown("**Pareto Chart — Profit + Cumulative %**")

    import plotly.graph_objects as go
    fig_pareto = go.Figure()

    # Bars: total profit per product
    fig_pareto.add_trace(go.Bar(
        x=pareto["Product Name"],
        y=pareto["Total_Profit"],
        name="Total Profit",
        marker_color="#E91E63"
    ))

    # Line: cumulative profit % (on a second y-axis)
    fig_pareto.add_trace(go.Scatter(
        x=pareto["Product Name"],
        y=pareto["Cumulative_Profit_%"],
        name="Cumulative Profit %",
        yaxis="y2",
        mode="lines+markers",
        line=dict(color="#F4B400", width=3)
    ))

    # Set up the two y-axes
    fig_pareto.update_layout(
	yaxis = dict(title = "Total Profit"),
	yaxis2 = dict(title = "Cumulative %", overlaying = "y", side = "right", range = [0,105]),
	title = "Profit Pareto Analysis",
	legend = dict(
		orientation = "h",
		yanchor = "bottom",
		y = 1.02,
		xanchor = "right",
		x = 1
	),
	xaxis = dict(tickangle = -45),
	margin = dict(b = 150)
    )	
    st.plotly_chart(fig_pareto, use_container_width=True)

    # --- Dependency indicators ---
    st.markdown("**Dependency Indicators**")

    # How many products make up 80% of profit?
    products_for_80 = (pareto["Cumulative_Profit_%"] <= 80).sum() + 1
    total_products = len(pareto)
    # Top product's share
    top_share = pareto.iloc[0]["Total_Profit"] / grand_total * 100

    c1, c2, c3 = st.columns(3)
    c1.metric("Products making 80% of profit", f"{products_for_80} of {total_products}")
    c2.metric("Top product's profit share", f"{top_share:.1f}%")
    c3.metric("Total products", f"{total_products}")

    st.info(
        f"⚠️ Just {products_for_80} out of {total_products} products generate about "
        f"80% of total profit. This shows the business is highly dependent on a few "
        f"products — a concentration risk to monitor."
    )


# ----------------------------------------------------------------------------
# FOOTER
# ----------------------------------------------------------------------------
st.markdown("---")
st.caption("Built with Streamlit • Nassau Candy Profitability Analysis • Vaibhav Zagade")
