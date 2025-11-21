import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Sales Analysis", page_icon="📈")
st.title("📈 Sales Analysis Dashboard")


# Cached data
@st.cache_data
def load_sales_data():
    return pd.DataFrame(
        {
            "month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"] * 3,
            "sales": [
                12,
                19,
                15,
                21,
                24,
                28,
                15,
                16,
                18,
                20,
                23,
                26,
                10,
                13,
                14,
                17,
                20,
                24,
            ],
            "region": ["North"] * 6 + ["South"] * 6 + ["West"] * 6,
        }
    )


df = load_sales_data()

region = st.sidebar.multiselect(
    "Select Regions", options=df["region"].unique(), default=df["region"].unique()
)

filtered_df = df[df["region"].isin(region)]

fig = px.line(
    filtered_df,
    x="month",
    y="sales",
    color="region",
    title="Monthly Sales by Region",
    markers=True,
)
st.plotly_chart(fig)

st.dataframe(filtered_df)
