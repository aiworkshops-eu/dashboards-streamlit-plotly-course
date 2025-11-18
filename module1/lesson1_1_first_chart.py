import pandas as pd
import plotly.express as px
import streamlit as st

st.title("📊 Sales Dashboard")

data = {
    "month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "sales": [1200, 1900, 1500, 2100, 2400, 2800],
}
df = pd.DataFrame(data)

fig = px.line(df, x="month", y="sales", title="Monthly Sales", markers=True)

st.plotly_chart(fig, width="stretch")
