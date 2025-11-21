import os

import streamlit as st
from config import DATA_PATH, DEBUG, config
from utils import load_data, validate_dataframe

st.title(config.APP_TITLE)


if DEBUG:
    db_password = os.getenv("DB_PASSWORD", None)
    if db_password:
        st.success("Loaded password")
    else:
        st.warning("Password not in environment")


# Load data
df = load_data(f"{DATA_PATH}/sales.csv")

# Validate data
if df is not None:
    is_valid, error_msg = validate_dataframe(
        df, required_columns=["date", "product", "sales"]
    )

    if not is_valid:
        st.error(f"Data validation failed: {error_msg}")
        st.stop()

    st.dataframe(df)
else:
    st.warning("No data available")
