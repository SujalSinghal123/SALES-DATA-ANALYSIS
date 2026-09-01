import streamlit as st
import pandas as pd
from pathlib import Path
import sys

# Project root path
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
st.write(
    "AI-powered sales intelligence that identifies "
    "revenue opportunities and recommends growth actions."
)

# Load dataset
DATA_PATH = BASE_DIR / "DATASET" / "online_sales_dataset.csv"

df = pd.read_csv(DATA_PATH)

# Basic metrics
df["Total Sales"] = (
    df["Quantity"]
    * df["UnitPrice"]
    * (1 - df["Discount"])
)

total_revenue = df["Total Sales"].sum()
total_orders = len(df)
total_quantity = df["Quantity"].sum()

col1, col2, col3 = st.columns(3)

col1.metric("💰 Total Revenue", f"₹{total_revenue:,.0f}")
col2.metric("🛒 Total Orders", f"{total_orders:,}")
col3.metric("📦 Items Sold", f"{total_quantity:,}")

st.divider()

# Growth analysis
st.subheader("🚀 AI Growth Opportunities")

opportunities = analyze_growth(df)
strategy = generate_growth_strategy(opportunities)

for item in strategy:
    st.info(
        f"### {item['product']}\n"
        f"**Sales:** ₹{item['sales']:,.2f}\n\n"
        f"**Priority:** {item['priority']}\n\n"
        f"**Recommended Action:** {item['action']}"
    )

st.divider()

st.subheader("📊 Top Products")

top_products = (
    df.groupby("Description")["Total Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

st.bar_chart(top_products)

st.success(
    "AI analysis complete — growth opportunities identified "
    "from merchant sales data."
)
