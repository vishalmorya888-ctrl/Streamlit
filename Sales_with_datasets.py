import streamlit as st
import pandas as pd

df = pd.read_csv("sales_data.csv")

st.title("Sales Dashboard")

st.subheader("Sales Dataset")
st.dataframe(df)

st.subheader("Sales Bar Chart")
st.bar_chart(df, x="Month", y="Sales")

st.subheader("Sales Trend")
st.line_chart(df, x="Month", y="Sales")
