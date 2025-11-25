import logging

import pandas as pd
import plotly.express as px
import streamlit as st
from config import config

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Page config
st.set_page_config(page_title=config.APP_NAME, layout="wide")

st.title(f"📊 {config.APP_NAME}")
st.caption(f"v{config.VERSION}")


@st.cache_data(ttl=600)
def load_data():
    logger.info("Loading data...")
    # In production, load from database or API
    df = pd.DataFrame({"product": ["A", "B", "C"], "sales": [100, 200, 150]})
    logger.info(f"Loaded {len(df)} rows")
    return df


df = load_data()

st.dataframe(df)
fig = px.bar(
    df,
    x="product",
    y="sales",
    title="Sales by Product",
    text_auto=True,
    color="sales",
    color_continuous_scale="Blues",
)
st.plotly_chart(fig)
