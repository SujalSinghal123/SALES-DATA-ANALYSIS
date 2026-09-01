import streamlit as st
import pandas as pd
from pathlib import Path
from growth_agent import analyze_growth

BASE_DIR = Path(__file__).resolve().parent.parent

st.set_page_config(
    page_title="AI Commerce Growth Agent",
    layout="wide"
)

st.title("🤖 AI Commerce Growth Agent")

st.write(
    "AI-powered analysis of sales data to identify "
    "revenue growth, upsell and cross-sell opportunities."
)

df = pd.read_csv(BASE_DIR / "DATASET" / "online_sales_dataset.csv")

opportunities = analyze_growth(df)

st.subheader("🚀 Growth Opportunities")

for item in opportunities:
    st.success(
        f"**{item['product']}** — "
        f"Sales: ₹{item['sales']:,.2f}\n\n"
        f"💡 {item['recommendation']}"
    )
