import pandas as pd
import streamlit as st

st.title("Qahwa Corner Sales Dashboard")

df = pd.read_csv("cafe_sales.csv")
branch = st.selectbox("Select Branch", sorted(df["branch"].dropna().unique()))
filtered = df[df["branch"] == branch]

st.metric("Total Revenue (SAR)", f"{filtered['total_sar'].sum():,.0f}")
st.bar_chart(
    filtered.groupby("product")["total_sar"]
    .sum()
    .sort_values(ascending=False)
)
