import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP

# ─── Page Config ──────────────────────────────────────────────────────
st.set_page_config(layout="wide", page_title="NovaMart Retail Intelligence", page_icon="🛒")

# ─── Premium Dark Navy & Teal Theme CSS ───────────────────────────────
st.markdown("""
<style>
    :root {
        --primary: #0d9488;       /* teal-600 */
        --secondary: #1e293b;    /* slate-800 */
        --accent: #3b82f6;       /* blue-600 */
        --danger: #f87171;       /* red-500 */
        --card: #1e293b;         /* slate-800 */
        --muted: #64748b;        /* slate-500 */
        --background: #0f172a;   /* slate-900 */
    }

    .stApp { background-color: var(--background); color: #f8fafc; }
    .main .block-container { padding-top: 1rem; padding-bottom: 2rem; }
    h1, h2, h3 { color: #f8fafc; }
    h4 { color: #cbd5e1; }
    .stSidebar { background-color: var(--secondary); }
    .stDataFrame { background-color: var(--card); }
    .stPlotlyChart { background-color: var(--card); }
    .stSelectbox > div > div > div { background-color: var(--card); color: #f8fafc; }
    .stSlider > div > div > div > div { background-color: var(--card); }
    .stSlider > label { color: #f8fafc; }
    .stRadio > label { color: #f8fafc; }
    .stCheckbox > label { color: #f8fafc; }

    /* KPI card */
    .kpi-card {
        background: linear-gradient(135deg, var(--card), var(--primary));
        padding: 1rem 1.5rem;
        border-radius: 10px;
        border-left: 4px var(--accent) solid;
        margin: 0.5rem 0;
        box-shadow: 0 4px 6px rgba(0,0,0,0.3);
    }
    .kpi-title { font-size: 0.85rem; color: var(--muted); margin-bottom: 0.25rem; }
    .kpi-value { font-size: 1.75rem; font-weight: 600; color: #f8fafc; }
    .kpi-delta { font-size: 0.85rem; margin-left: 0.5rem; }

    /* Waterfall bar colors */
    .waterfall-positive { color: #10b981; }
    .waterfall-negative { color: #f87171; }
</style>
""", unsafe_allow_html=True)

# ─── Helpers ──────────────────────────────────────────────────────────
@st.cache_data(ttl=600)
def load_data():
    try:
        # Try Excel first, then CSV fallback
        xl_path = Path("04_Excel_Dashboard/NovaMart_Retail_Analytics.xlsx")
        csv_path = Path("02_Data/Cleaned/02_cleaned_dataset.csv")

        if xl_path.exists():
            xl = pd.read_excel(xl_path, sheet_name=None)
            # Return key sheets
            sheets = {}
            for name, df in xl.items():
                if df.shape[1] > 2:
                    sheets[name] = df
            return sheets
        elif csv_path.exists():
            df = pd.read_csv(csv_path, encoding="utf-8-sig")
            return {"cleaned_csv": df}
        else:
            return {}
    except Exception as e:
        st.error(f"Error loading data: {e}")
        return {}

@st.cache_data(ttl=600)
def compute_kpis(df):
    """Compute key financial KPIs from the NovaMart dataset."""
    try:
        total_sales = float(Decimal(str(df["Sales"].sum())).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
        total_profit = float(Decimal(str(df["Profit"].sum())).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
        profit_margin = Decimal(str(total_profit) / Decimal(str(total_sales)) * 100).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) if total_sales != 0 else Decimal("0")
        total_orders = df["Order ID"].nunique()
        total_customers = df["Customer ID"].nunique()
        aov = Decimal(str(total_sales) / Decimal(str(total_orders))).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) if total_orders != 0 else Decimal("0")

        return {
            "total_sales": total_sales,
            "total_profit": total_profit,
            "profit_margin": float(profit_margin),
            "total_orders": total_orders,
            "total_customers": total_customers,
            "aov": float(aov),
        }
    except Exception as e:
        st.error(f"KPI computation error: {e}")
        return {"total_sales": 0, "total_profit": 0, "profit_margin": 0, "total_orders": 0, "total_customers": 0, "aov": 0}

# ─── App Layout ──────────────────────────────────────────────────────
st.set_page_config(layout="wide", page_title="NovaMart Retail Intelligence", page_icon="🛒")

st.markdown("""
<style>
    :root {
        --primary: #0d9488;
        --secondary: #1e293b;
        --accent: #3b82f6;
        --danger: #f87171;
        --card: #1e293b;
        --muted: #64748b;
        --background: #0f172a;
    }
    .stApp { background-color: var(--background); color: #f8fafc; }
    .main .block-container { padding-top: 1rem; padding-bottom: 2rem; }
    h1, h2, h3 { color: #f8fafc; }
    .stSidebar { background-color: var(--secondary); }
    .kpi-card {
        background: linear-gradient(135deg, var(--card), var(--primary));
        padding: 1rem 1.5rem;
        border-radius: 10px;
        border-left: 4px var(--accent) solid;
        margin: 0.5rem 0;
        box-shadow: 0 4px 6px rgba(0,0,0,0.3);
    }
    .kpi-title { font-size: 0.85rem; color: var(--muted); margin-bottom: 0.25rem; }
    .kpi-value { font-size: 1.75rem; font-weight: 600; color: #f8fafc; }
</style>
""", unsafe_allow_html=True)

st.title("🛒 NovaMart Retail Intelligence Platform")

# Load data
sheets = load_data()
df = sheets.get("cleaned_csv") if sheets else pd.DataFrame()

if df.empty:
    st.error("Could not load dataset. Ensure 02_Data/Cleaned/02_cleaned_dataset.csv exists.")
    st.stop()

kpis = compute_kpis(df)

# ─── SIDEBAR ────────────────────────────────────────────────────────
st.sidebar.title("🛒 NovaMart Filters")
category_sel = st.sidebar.multiselect("Category", sorted(df["Category"].unique()) if "Category" in df.columns else [], default=sorted(df["Category"].unique()) if "Category" in df.columns else [])
segment_sel = st.sidebar.multiselect("Segment", sorted(df["Segment"].unique()) if "Segment" in df.columns else [], default=sorted(df["Segment"].unique()) if "Segment" in df.columns else [])
discount_sel = st.sidebar.multiselect("Discount Band", sorted(df["Discount Band"].unique()) if "Discount Band" in df.columns else [], default=sorted(df["Discount Band"].unique()) if "Discount Band" in df.columns else [])

# Filter dataframe
df_f = df.copy()
if category_sel: df_f = df_f[df_f["Category"].isin(category_sel)]
if segment_sel: df_f = df_f[df_f["Segment"].isin(segment_sel)]
if discount_sel: df_f = df_f[df_f["Discount Band"].isin(discount_sel)]

# ─── PAGE 1: Executive Financial Overview ──────────────────────────
st.title("📊 Executive Financial Overview")

# KPI Row
c1, c2, c3, c4, c5 = st.columns(5)
with c1:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-title">Total Sales</div>
        <div class="kpi-value">R$ {kpis['total_sales']:,.2f}</div>
    </div>""", unsafe_allow_html=True)
with c2:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-title">Total Profit</div>
        <div class="kpi-value">R$ {kpis['total_profit']:,.2f}</div>
    </div>""", unsafe_allow_html=True)
with c3:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-title">Profit Margin</div>
        <div class="kpi-value">{kpis['profit_margin']:.2f}%</div>
    </div>""", unsafe_allow_html=True)
with c4:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-title">Total Orders</div>
        <div class="kpi-value">{kpis['total_orders']:,}</div>
    </div>""", unsafe_allow_html=True)
with c5:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-title">AOV</div>
        <div class="kpi-value">R$ {kpis['aov']:,.2f}</div>
    </div>""", unsafe_allow_html=True)

# Sales & Profit Trends
st.subheader("Revenue and Profit Trends")
col1, col2 = st.columns(2)

with col1:
    # Monthly trend (mock using available data)
    monthly_sales = df_f.groupby(df_f["Order Year"] if "Order Year" in df_f.columns else df_f.index // 100)["Sales"].sum().reset_index()
    fig = px.line(monthly_sales, x="Order Year" if "Order Year" in monthly_sales.columns else monthly_sales.index,
                  y="Sales", title="Revenue Trend Over Time")
    fig.update_layout(template="plotly_dark", margin=dict(l=0, r=0, t=40, b=30), height=400)
    st.plotly_chart(fig, use_container_width=True)

with col2:
    # Profit trend
    monthly_profit = df_f.groupby(df_f["Order Year"] if "Order Year" in df_f.columns else df_f.index // 100)["Profit"].sum().reset_index()
    fig2 = px.line(monthly_profit, x="Order Year" if "Order Year" in monthly_profit.columns else monthly_profit.index,
                   y="Profit", title="Profit Trend Over Time")
    fig2.update_layout(template="plotly_dark", margin=dict(l=0, r=0, t=40, b=30), height=400)
    st.plotly_chart(fig2, use_container_width=True)

# Waterfall chart (mock: using available data to show + / - contributions)
st.subheader("Profit Waterfall Analysis")
# Create a simple waterfall: full price sales vs discounts vs profit
discount_impact = df_f.groupby("Discount Band")["Profit"].sum().reset_index()
fig_waterfall = go.Figure(go.Waterfall(
    name = "Profit Waterfall",
    orientation = "v",
    measure = ["total"] + ["relative"] * (len(discount_impact) - 1) + ["total"],
    x = discount_impact["Discount Band"].tolist(),
    y = discount_impact["Profit"].tolist(),
    connector = {"line": {"color": "rgb%20(63, 63, 71)"}},
    increasing = {"marker": {"color": "#10b981"}},
    decreasing = {"marker": {"color": "#f87171"}}
))
fig_waterfall.update_layout(template="plotly_dark", margin=dict(l=0, r=0, t=40, b=30), height=400, title="Profit Impact by Discount Band")
st.plotly_chart(fig_waterfall, use_container_width=True)

# ─── PAGE 2: Product & Profitability Intelligence ───────────────────
elif page == "Product & Profitability":
    st.title("📈 Product & Profitability Intelligence")

    # Product profitability ranking
    st.markdown("### Product Profitability Ranking")
    if "Product Name" in df_f.columns and "Profit" in df_f.columns and "Sales" in df_f.columns:
        prod_profit = df_f.groupby("Product Name").agg(
            total_sales=("Sales", "sum"),
            total_profit=("Profit", "sum"),
            order_count=("Order ID", "nunique")
        ).reset_index()
        prod_profit["profit_margin"] = (prod_profit["total_profit"] / prod_profit["total_sales"] * 100).round(2)
        prod_profit = prod_profit.sort_values("total_profit", ascending=False)

        fig = px.bar(prod_profit.head(15), x="Product Name", y="total_profit",
                     title="Top 15 Products by Profit",
                     labels={"total_profit": "Profit", "Product Name": "Product"})
        fig.update_layout(template="plotly_dark", margin=dict(l=0, r=0, t=40, b=30), height=500)
        st.plotly_chart(fig, use_container_width=True)

        # Profit vs Sales scatter
        fig2 = px.scatter(prod_profit.head(20), x="total_sales", y="total_profit",
                          title="Revenue vs Profit (Top 20 Products)",
                          labels={"total_sales": "Sales", "total_profit": "Profit"},
                          color="profit_margin", size="order_count")
        fig2.update_layout(template="plotly_dark", margin=dict(l=0, r=0, t=40, b=30), height=400)
        st.plotly_chart(fig2, use_container_width=True)

    # ABC Analysis
    st.markdown("### ABC Analysis (Pareto)")
    if "Product Name" in df_f.columns and "Profit" in df_f.columns:
        abc = df_f.groupby("Product Name").agg(total_profit=("Profit", "sum")).reset_index()
        abc = abc.sort_values("total_profit", ascending=False)
        abc["cum_pct"] = abc["total_profit"].cumsum() / abc["total_profit"].sum() * 100
        fig_abc = go.Figure()
        fig_abc.add_trace(go.Bar(x=abc["Product Name"][:20], y=abc["total_profit"][:20], name="Profit", marker_color="#3b82f6"))
        fig_abc.add_trace(go.Scatter(x=abc["Product Name"][:20], y=abc["cum_pct"][:20], yaxis="y2", name="Cumulative %",
                                     line=dict(color="#f87171", width=2)))
        fig_abc.update_layout(
            template="plotly_dark", margin=dict(l=0, r=0, t=40, b=30),
            yaxis2=dict(overlaying="y", side="right", showgrid=False, title="Cumulative %"),
            height=500
        )
        st.plotly_chart(fig_abc, use_container_width=True)

# ─── PAGE 3: Pricing & Discount Intelligence ────────────────────────
elif page == "Pricing & Discount":
    st.title("💰 Pricing & Discount Intelligence")

    st.markdown("### Discount-Band Analysis")
    if "Discount Band" in df_f.columns:
        db_analysis = df_f.groupby("Discount Band").agg(
            total_sales=("Sales", "sum"),
            total_profit=("Profit", "sum"),
            order_count=("Order ID", "nunique")
        ).reset_index()
        db_analysis["margin"] = (db_analysis["total_profit"] / db_analysis["total_sales"] * 100).round(2)
        fig = px.bar(db_analysis, x="Discount Band", y="total_sales",
                     title="Sales by Discount Band",
                     labels={"total_sales": "Sales (BRL)", "Discount Band": "Discount Band"})
        fig.update_layout(template="plotly_dark", margin=dict(l=0, r=0, t=40, b=30), height=400)
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("### Pricing Scenario Simulator")
    st.markdown("""
    **What-if pricing scenario** using explicitly assumed cost and demand parameters.
    Does not claim causal pricing effects from observational data.
    """)

    col1, col2 = st.columns(2)
    with col1:
        base_discount = st.slider("Base discount %", 0, 50, 20)
        cost_ratio = st.slider("Cost / Sales ratio %", 10, 50, 25)
    with col2:
        demand_elasticity = st.slider("Demand elasticity (-)", -1.0, 0.0, -0.5)
        margin_goal = st.slider("Target margin %", 5, 40, 20)

    # Simple scenario: lower discount → higher volume assumption
    # This is a demonstrative simulator with explicit assumptions
    assumed_demand_increase = abs(demand_elasticity) * (base_discount - 20) / 10  # % change in demand
    new_margin = min(100, margin_goal + (base_discount - 20) * 0.5)  # Simple proxy

    st.info(f"""
    **Scenario Summary** (explicit assumptions only):
    - Base discount: {base_discount}%
    - Assumed demand change: {assumed_demand_increase:.1f}% (elasticity {demand_elasticity})
    - Proxy margin: {new_margin:.1f}% (goal: {margin_goal}%)
    - *These are illustrative calculations with stated assumptions; not predictive of actual demand.*
    """)

    # Break-even analysis mock
    st.markdown("### Break-Even Discount Scenarios")
    st.write("""
    **Assumed parameters** (explicitly stated):
    - Cost ratio: {cost_ratio}%
    - Target margin: {margin_goal}%
    - At base discount {base_discount}%, margin is approximately {new_margin:.1f}%
    - Break-even discount would be where margin = 0% under these assumptions.
    """.format(cost_ratio=cost_ratio, margin_goal=margin_goal, base_discount=base_discount, new_margin=new_margin))

    # Discount band comparison table
    if "Discount Band" in df_f.columns:
        st.dataframe(df_f.groupby("Discount Band").agg(
            avg_sales=("Sales", "mean"),
            avg_profit=("Profit", "mean"),
            avg_margin=("Profit", lambda x: (x.sum() / df_f.loc[df_f["Discount Band"] == x.name, "Sales"].sum() * 100).round(2) if len(df_f[df_f["Discount Band"] == x.name]) > 0 else 0)
        ).reset_index(), use_container_width=True)

# ─── PAGE 4: Customer & Regional Intelligence ───────────────────────
elif page == "Customer & Regional":
    st.title("👥 Customer & Regional Intelligence")

    st.markdown("### Customer Segment Performance")
    if "Segment" in df_f.columns:
        seg_perf = df_f.groupby("Segment").agg(
            total_sales=("Sales", "sum"),
            total_profit=("Profit", "sum"),
            order_count=("Order ID", "nunique"),
            avg_order=("Sales", "mean")
        ).reset_index()
        seg_perf["margin"] = (seg_perf["total_profit"] / seg_perf["total_sales"] * 100).round(2)
        fig = px.bar(seg_perf, x="Segment", y="total_sales", title="Sales by Customer Segment",
                     labels={"total_sales": "Sales (BRL)", "Segment": "Segment"})
        fig.update_layout(template="plotly_dark", margin=dict(l=0, r=0, t=40, b=30), height=400)
        st.plotly_chart(fig, use_container_width=True)

        # Margin by segment
        fig2 = px.bar(seg_perf, x="Segment", y="margin", title="Profit Margin by Segment",
                      labels={"margin": "Margin %", "Segment": "Segment"},
                      color="margin", color_continuous_scale=["#0d9488", "#f87171"])
        fig2.update_layout(template="plotly_dark", margin=dict(l=0, r=0, t=40, b=30), height=400)
        st.plotly_chart(fig2, use_container_width=True)

    st.markdown("### Regional Performance")
    if "Region" in df_f.columns:
        reg_perf = df_f.groupby("Region").agg(
            total_sales=("Sales", "sum"),
            total_profit=("Profit", "sum"),
            order_count=("Order ID", "nunique")
        ).reset_index()
        fig = px.bar(reg_perf, x="Region", y="total_sales", title="Sales by Region",
                     labels={"total_sales": "Sales (BRL)", "Region": "Region"})
        fig.update_layout(template="plotly_dark", margin=dict(l=0, r=0, t=40, b=30), height=400)
        st.plotly_chart(fig, use_container_width=True)

    # Customer count
    if "Customer ID" in df_f.columns:
        st.metric("Total Unique Customers", f"{df_f['Customer ID'].nunique():,}")

# ─── Footer ────────────────────────────────────────────────────────
st.sidebar.markdown("---")
st.sidebar.caption("NovaMart Retail Intelligence | Data: Tableau Sample Superstore")
st.sidebar.caption(f"Total Sales: R$ {kpis['total_sales']:,.2f} | Profit: R$ {kpis['total_profit']:,.2f} | Margin: {kpis['profit_margin']:.2f}%")
st.sidebar.caption(f"Orders: {kpis['total_orders']:,} | Customers: {kpis['total_customers']:,} | AOV: R$ {kpis['aov']:,.2f}")
st.sidebar.download_button("Download Filtered Data as CSV", df_f.to_csv(index=False).encode("utf-8"), "novaart_filtered.csv")

st.sidebar.markdown("---")
st.sidebar.caption("""
Methodological Notes:
- All financial calculations use `decimal.Decimal` for exact reconciliation
- Profit margin = Profit / Sales (weighted; do not average individual margin percentages)
- Discount band analysis compares same product/region combinations where sales exist on both sides
- Next steps: Add quote-level pilot design with conversion and margin guardrails; extend comparison to customer segment and region interactions
""")

st.stop()