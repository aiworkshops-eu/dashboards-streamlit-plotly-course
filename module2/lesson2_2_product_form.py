import pandas as pd
import plotly.express as px
import streamlit as st

st.title("📦 Product Catalog Manager")

if "products" not in st.session_state:
    st.session_state.products = []

st.subheader("Add New Product")


with st.form("product_form", clear_on_submit=True):
    col1, col2 = st.columns(2)

    with col1:
        product_name = st.text_input("Product Name")
        category = st.selectbox(
            "Category", ["Electronics", "Clothing", "Food", "Books", "Other"]
        )

    with col2:
        price = st.number_input("Price ($)", min_value=0.0, value=10.0)
        quantity = st.number_input("Quantity", min_value=0, value=1)

    submitted = st.form_submit_button("➕ Add Product")

    if submitted and product_name:
        new_product = {
            "name": product_name,
            "category": category,
            "price": price,
            "quantity": quantity,
            "total_value": price * quantity,
        }
        st.session_state.products.append(new_product)
        st.success(f"✅ Added {product_name}")


if len(st.session_state.products) > 0:
    st.divider()
    st.subheader("Current Catalog")

    df = pd.DataFrame(st.session_state.products)

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Products", len(df))
    col2.metric("Total Items", int(df["quantity"].sum()))
    col3.metric("Inventory Value", f"${df['total_value'].sum():,.2f}")

    col1, col2 = st.columns(2)

    with col1:
        category_counts = df["category"].value_counts().reset_index()
        category_counts.columns = ["category", "count"]
        fig1 = px.pie(
            category_counts,
            names="category",
            values="count",
            title="Products by Category",
        )
        st.plotly_chart(fig1, width="stretch")

    with col2:
        category_value = df.groupby("category")["total_value"].sum().reset_index()
        fig2 = px.bar(
            category_value,
            x="category",
            y="total_value",
            title="Inventory Value by Category",
            labels={"total_value": "Value ($)"},
        )
        st.plotly_chart(fig2, width="stretch")

    with st.expander("📋 View All Products"):
        st.dataframe(df)

    if st.button("🗑️ Clear Catalog"):
        st.session_state.products = []
        st.rerun()

else:
    st.info("No products in catalog. Add your first product above!")
