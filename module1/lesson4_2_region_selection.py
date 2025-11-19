import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(layout="wide")
st.title("🌍 Regional Sales Dashboard")

df = pd.DataFrame(
    {
        "month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"] * 3,
        "sales": [
            1200,
            1900,
            1500,
            2100,
            2400,
            2800,
            1500,
            1600,
            1800,
            2000,
            2300,
            2600,
            1000,
            1300,
            1400,
            1700,
            2000,
            2400,
        ],
        "region": ["North"] * 6 + ["South"] * 6 + ["West"] * 6,
    }
)

st.sidebar.header("Controls")

selected_region = st.sidebar.selectbox(
    "Select Region", options=["All"] + list(df["region"].unique())
)

chart_type = st.sidebar.radio("Chart Type", options=["Line", "Bar"])

regions = st.sidebar.multiselect(
    "Select Regions", options=["North", "South", "West"], default=["North", "South"]
)

if selected_region == "All":
    display_df = df
else:
    display_df = df[df["region"] == selected_region]


if selected_region == "All" and len(regions) > 0:
    display_df = df[df["region"].isin(regions)]


col1, col2 = st.columns(2)
col1.metric("Total Sales", f"${display_df['sales'].sum():,}")
col2.metric("Avg Sales", f"${display_df['sales'].mean():.0f}")

if chart_type == "Line":
    fig = px.line(
        display_df,
        x="month",
        y="sales",
        color="region" if selected_region == "All" else None,
        markers=True,
    )
else:
    fig = px.bar(
        display_df,
        x="month",
        y="sales",
        color="region" if selected_region == "All" else None,
    )

st.plotly_chart(fig, width="stretch")
