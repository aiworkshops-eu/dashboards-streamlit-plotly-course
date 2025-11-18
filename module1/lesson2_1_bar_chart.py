import pandas as pd
import plotly.express as px
import streamlit as st

st.title("📊 Product Revenue Dashboard")

data = {
    "product": ["Laptop", "Phone", "Tablet", "Monitor"],
    "revenue": [45000, 62300, 20400, 28000],
}
df = pd.DataFrame(data)

fig = px.bar(
    df,
    x="product",
    y="revenue",
    title="Revenue by Product",
    text_auto=True,
    color="revenue",
    color_continuous_scale="Blues",
)

st.plotly_chart(fig, width="stretch")
