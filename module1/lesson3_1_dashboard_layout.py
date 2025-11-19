import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="Our company's success",
    page_icon="https://www.aiworkshops.eu/favicon-32x32.png",
    layout="wide",
)
st.title("📊 Sales Performance Dashboard")


df_sales = pd.DataFrame(
    {
        "month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
        "sales": [1200, 1900, 1500, 2100, 2400, 2800],
    }
)

df_products = pd.DataFrame(
    {
        "product": ["Laptop", "Phone", "Tablet", "Monitor"],
        "revenue": [45000, 62300, 20400, 28000],
    }
)

col1, col2, col3 = st.columns(3)
col1.metric("Total Sales", f"${df_sales['sales'].sum():,}", delta="12.5%")
col2.metric("Avg Sales", f"${df_sales['sales'].mean():.0f}", delta="8.3%")
col3.metric("Best Month", df_sales.loc[df_sales["sales"].idxmax(), "month"])

st.divider()

col1, col2 = st.columns(2)

with col1:
    fig1 = px.line(
        df_sales, x="month", y="sales", title="Monthly Sales Trend", markers=True
    )
    st.plotly_chart(fig1)

with col2:
    fig2 = px.bar(
        df_products,
        x="product",
        y="revenue",
        title="Revenue by Product",
        text_auto=True,
    )
    st.plotly_chart(fig2)

with st.expander("🥧 Product Details") as expand:
    fig3 = px.pie(df_products, "product", "revenue")
    st.plotly_chart(fig3)
