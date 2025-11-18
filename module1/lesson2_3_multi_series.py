import pandas as pd
import plotly.express as px
import streamlit as st

st.title("💰 Marketing ROI Analysis")

# Marketing campaign data
data = {
    "campaign": [
        "Social Media",
        "Email",
        "TV",
        "Radio",
        "Print",
        "Influencer",
        "SEO",
        "Events",
        "Podcast",
        "Billboard",
    ],
    "ad_spend": [5000, 2000, 15000, 8000, 3000, 7000, 4000, 10000, 3500, 12000],
    "revenue": [25000, 12000, 45000, 20000, 8000, 35000, 28000, 32000, 15000, 30000],
    "impressions": [
        50000,
        15000,
        200000,
        80000,
        10000,
        90000,
        120000,
        25000,
        40000,
        150000,
    ],
    "channel": [
        "Digital",
        "Digital",
        "Traditional",
        "Traditional",
        "Traditional",
        "Digital",
        "Digital",
        "Traditional",
        "Digital",
        "Traditional",
    ],
}
df = pd.DataFrame(data)

fig = px.scatter(
    df,
    x="ad_spend",
    y="revenue",
    size="impressions",  # Bubble size
    color="channel",  # Color by category
    hover_name="campaign",
    title="Ad Spend vs Revenue (sized by impressions)",
    labels={"ad_spend": "Ad Spend ($)", "revenue": "Revenue ($)"},
)


st.plotly_chart(fig, width="stretch")
