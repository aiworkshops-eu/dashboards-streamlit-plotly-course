import pandas as pd
import plotly.express as px
import streamlit as st

st.title("🥧 Market Share Dashboard")

# Market share data
data = {
    "company": ["Company A", "Company B", "Company C", "Company D", "Others"],
    "market_share": [35, 28, 18, 12, 7],
}
df = pd.DataFrame(data)

fig = px.pie(
    df,
    names="company",
    values="market_share",
    title="Market Share by Company",
    hole=0.3,
)

st.plotly_chart(fig, width="stretch")

st.subheader("Market Share Details")
df["percentage"] = df["market_share"].apply(lambda x: f"{x}%")
st.dataframe(df[["company", "percentage"]], width="stretch")
