import streamlit as st
import pandas as pd

df = pd.read_csv("sales_data.csv")

st.title("Sales Dashboard")

st.subheader("Sales Dataset")
st.dataframe(df)

df["Sale_Date"] = pd.to_datetime(df["Sale_Date"])

df["Month"] = df["Sale_Date"].dt.to_period("M").astype(str)

monthly_sales = df.groupby("Month")["Sales_Amount"].sum()

st.subheader("Monthly Sales Bar Chart")
st.bar_chart(monthly_sales)

st.subheader("Monthly Sales Trend")
st.line_chart(monthly_sales)
