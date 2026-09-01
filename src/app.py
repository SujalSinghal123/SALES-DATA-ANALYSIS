import streamlit as st
import pandas as pd
from pathlib import Path
import sys

# Project root
BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(BASE_DIR))

from src.growth_agent import analyze_growth
from src.recommendations import generate_growth_strategy


st.set_page_config(
    page_title="AI Commerce Growth Agent",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Commerce Growth Agent")
st.caption(
    "AI-powered revenue intelligence for smarter upselling, "
    "cross-selling and merchant growth."
)

# -----------------------------
# Load Dataset
# -----------------------------

DATA_PATH = BASE_DIR / "DATASET" / "online_sales_dataset.csv"

df = pd.read_csv(DATA_PATH)

# Calculate revenue
df["Total Sales"] = (
    df["Quantity"]
    * df["UnitPrice"]
    * (1 - df["Discount"])
)

# -----------------------------
# Dashboard Metrics
# -----------------------------

total_revenue = df["Total Sales"].sum()
total_orders = len(df)
total_quantity = df["Quantity"].sum()

col1, col2, col3 = st.columns(3)

col1.metric(
    "💰 Total Revenue",
    f"₹{total_revenue:,.0f}"
)

col2.metric(
    "🛒 Total Orders",
    f"{total_orders:,}"
)

col3.metric(
    "📦 Items Sold",
    f"{total_quantity:,}"
)

st.divider()

# -----------------------------
# AI Growth Analysis
# -----------------------------

st.subheader("🚀 AI Growth Opportunities")

opportunities = analyze_growth(df)

strategy = generate_growth_strategy(opportunities)

for index, item in enumerate(strategy):

    with st.container(border=True):

        st.markdown(
            f"### {index + 1}. {item['product']}"
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Current Sales",
            f"₹{item['sales']:,.2f}"
        )

        col2.metric(
            "Priority",
            item["priority"]
        )

        col3.metric(
            "Potential Revenue",
            f"₹{item['potential_revenue']:,.2f}"
        )

        st.write(
            f"**💡 Why:** {item['reason']}"
        )

        st.write(
            f"**🎯 Recommended Action:** {item['action']}"
        )

        approve_col, reject_col = st.columns(2)

        with approve_col:
            if st.button(
                "✅ Approve",
                key=f"approve_{index}"
            ):
                st.success(
                    f"Growth action approved for {item['product']}."
                )

        with reject_col:
            if st.button(
                "❌ Reject",
                key=f"reject_{index}"
            ):
                st.warning(
                    f"Growth action rejected for {item['product']}."
                )

# -----------------------------
# Top Products
# -----------------------------

st.divider()

st.subheader("📊 Top Products by Revenue")

top_products = (
    df.groupby("Description")["Total Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

st.bar_chart(top_products)

# -----------------------------
# Growth Summary
# -----------------------------

st.divider()

total_opportunity = sum(
    item["potential_revenue"]
    for item in strategy
)

st.subheader("📈 Growth Opportunity Summary")

st.metric(
    "Estimated Revenue Opportunity",
    f"₹{total_opportunity:,.2f}"
)

st.success(
    "AI analysis completed. The system has identified "
    "potential upsell, cross-sell and promotional opportunities."
)
