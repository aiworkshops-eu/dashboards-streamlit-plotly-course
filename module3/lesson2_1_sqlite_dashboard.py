import sqlite3

import pandas as pd
import streamlit as st

st.title("SQLite Database Dashboard")


@st.cache_resource
def get_db_connection(db_path: str = "sales.db"):
    """Cached database connection"""
    return sqlite3.connect(db_path, check_same_thread=False)


@st.cache_data(ttl=600)
def query_sales_data(_conn, category: str | None = None) -> pd.DataFrame:
    try:
        if category:
            query = f"SELECT * FROM sales WHERE category = '{category}'"
        else:
            query = "SELECT * FROM sales"

        df = pd.read_sql_query(query, _conn)
        return df
    except Exception as e:
        st.error(f"Query error: {str(e)}")

    return pd.DataFrame()


conn = get_db_connection()

category = st.sidebar.selectbox("Category", ["All", "Electronics", "Clothing"])

if category == "All":
    df = query_sales_data(conn)
else:
    df = query_sales_data(conn, category)

if not df.empty:
    st.metric("Total Records", len(df))
    st.dataframe(df)
else:
    st.warning("No data found")
