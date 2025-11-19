from datetime import timedelta

import pandas as pd
import plotly.express as px
import streamlit as st

st.title("📅 Sales Date Range Dashboard")

# Generate sample daily sales data (Q2 2025)
dates = pd.date_range(start="2025-04-01", end="2025-06-30", freq="D")

# Create realistic sales patterns (weekdays higher, weekends lower)
sales_values = []
orders_values = []
base_sales = 5000

for date in dates:
    # Weekend sales are lower
    if date.dayofweek >= 5:  # Saturday or Sunday
        daily_sales = base_sales * 0.6 + (date.day % 7) * 100
    else:  # Weekdays
        daily_sales = base_sales + (date.day % 10) * 150

    sales_values.append(daily_sales)

sales_df = pd.DataFrame(
    {
        "date": dates,
        "sales": sales_values,
    }
)

st.sidebar.header("Date Range")
col1, col2 = st.sidebar.columns(2)

min_date = sales_df["date"].min().date()
max_date = sales_df["date"].max().date()

start_date = col1.date_input(
    "Start", value=max_date - timedelta(days=90), min_value=min_date, max_value=max_date
)

end_date = col2.date_input(
    "End", value=max_date, min_value=min_date, max_value=max_date
)

mask = (sales_df["date"].dt.date >= start_date) & (sales_df["date"].dt.date <= end_date)
filtered_df = sales_df[mask]

fig = px.line(
    filtered_df,
    x="date",
    y="sales",
    title=f"Sales from {start_date} to {end_date}",
    labels={"sales": "Sales ($)", "date": "Date"},
)
st.plotly_chart(fig)
