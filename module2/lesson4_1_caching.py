import time

import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st

st.title("⚡ Performance-Optimized Dashboard")


@st.cache_data
def load_sales_data():
    time.sleep(2)

    dates = pd.date_range("2023-01-01", "2024-12-31", freq="D")
    df = pd.DataFrame(
        {
            "date": dates,
            "sales": 1000 + np.random.randn(len(dates)).cumsum() * 100,
            "category": np.random.choice(["A", "B", "C"], len(dates)),
            "region": np.random.choice(["North", "South", "East", "West"], len(dates)),
        }
    )
    return df


with st.spinner("Loading data..."):
    df = load_sales_data()


st.success(f"✅ Loaded {len(df):,} rows of data")

st.sidebar.header("Filters")
selected_category = st.sidebar.multiselect(
    "Categories", options=df["category"].unique(), default=df["category"].unique()
)

selected_region = st.sidebar.selectbox(
    "Region", options=["All"] + list(df["region"].unique())
)

# Filter data
filtered_df = df[df["category"].isin(selected_category)]
if selected_region != "All":
    filtered_df = filtered_df[filtered_df["region"] == selected_region]

col1, col2, col3 = st.columns(3)
col1.metric("Total Sales", f"${filtered_df['sales'].sum():,.0f}")
col2.metric("Avg Daily Sales", f"${filtered_df['sales'].mean():,.0f}")
col3.metric("Days", len(filtered_df))

# Chart
fig = px.line(
    filtered_df, x="date", y="sales", color="category", title="Sales Trend by Category"
)
st.plotly_chart(fig, width="stretch")
