import pandas as pd
import plotly.express as px
import streamlit as st

st.title("🎚️ Interactive Sales Filter")

df = pd.DataFrame(
    {
        "month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
        "sales": [1200, 1900, 1500, 2100, 2400, 2800],
    }
)

st.sidebar.header("Filters")
min_sales = st.sidebar.slider(
    "Minimum Sales", min_value=1000, max_value=3000, value=1000
)

filtered_df = df[df["sales"] >= min_sales]

st.metric("Months Shown", len(filtered_df))

fig = px.bar(
    filtered_df, x="month", y="sales", title=f"Sales ≥ ${min_sales}", text_auto=True
)
st.plotly_chart(fig, width="stretch")
