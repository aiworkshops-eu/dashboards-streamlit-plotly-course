import pandas as pd
import plotly.express as px
import streamlit as st

st.title("🔍 Product Search Dashboard")

# Sample product data
products_df = pd.DataFrame(
    {
        "product": [
            "Laptop Pro",
            "Laptop Air",
            "Phone X",
            "Phone Max",
            "Tablet Mini",
            "Tablet Pro",
            "Monitor 4K",
            "Monitor HD",
        ],
        "category": [
            "Laptop",
            "Laptop",
            "Phone",
            "Phone",
            "Tablet",
            "Tablet",
            "Monitor",
            "Monitor",
        ],
        "price": [1299, 999, 899, 1099, 399, 599, 499, 299],
        "sales": [450, 720, 1200, 890, 540, 320, 380, 510],
    }
)

st.sidebar.header("Search & Filters")
search_term = st.sidebar.text_input("Search Products", "").lower()
max_price = st.sidebar.number_input(
    "Maximum Price ($)", min_value=0, max_value=2000, value=2000, step=50
)

filtered_df = products_df[
    (products_df["product"].str.lower().str.contains(search_term))
    & (products_df["price"] <= max_price)
]

col1, col2 = st.columns(2)
col1.metric("Products Found", len(filtered_df))
col2.metric("Total Sales", f"{filtered_df['sales'].sum():,} units")

if len(filtered_df) > 0:
    fig = px.bar(
        filtered_df,
        x="product",
        y="sales",
        color="price",
        title="Product Sales",
        hover_data=["category", "price"],
    )
    st.plotly_chart(fig)
else:
    st.warning("No products match your search criteria")
