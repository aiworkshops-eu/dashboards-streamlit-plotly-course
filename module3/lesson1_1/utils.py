import logging

import pandas as pd
import streamlit as st

logger = logging.getLogger(__name__)


def validate_dataframe(df: pd.DataFrame, required_columns: list) -> tuple[bool, str]:
    if df is None or df.empty:
        return False, "DataFrame is empty"

    missing_cols = set(required_columns) - set(df.columns)
    if missing_cols:
        return False, f"Missing columns: {', '.join(missing_cols)}"

    return True, ""


@st.cache_data(ttl=3600)
def load_data(filepath: str):
    try:
        df = pd.read_csv(filepath)
        logger.info(f"Loaded {len(df)} rows from {filepath}")
        return df
    except FileNotFoundError:
        logger.error(f"File not found: {filepath}")
        st.error(f"Data file not found: {filepath}")
        return None
    except Exception as e:
        logger.error(f"Error loading data: {str(e)}")
        st.error(f"Error loading data: {str(e)}")
        return None
