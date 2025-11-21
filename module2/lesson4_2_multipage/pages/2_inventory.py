import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Inventory", page_icon="📦")
st.title("📦 Inventory Management")


@st.cache_data
def load_inventory():
    return pd.DataFrame(
        {
            "product": ["Widget A", "Widget B", "Gadget X", "Gadget Y", "Tool Z"],
            "stock": [450, 120, 780, 45, 230],
            "reorder_point": [200, 150, 500, 100, 200],
            "status": ["OK", "Low", "OK", "Critical", "OK"],
        }
    )


df = load_inventory()

critical = df[df["status"] == "Critical"]
if len(critical) > 0:
    st.error(f"⚠️ {len(critical)} product(s) critically low on stock!")

# Chart
fig = px.bar(
    df,
    x="product",
    y="stock",
    color="status",
    title="Current Stock Levels",
    color_discrete_map={"OK": "green", "Low": "orange", "Critical": "red"},
)
fig.add_scatter(
    x=df["product"],
    y=df["reorder_point"],
    mode="markers",
    name="Reorder Point",
    marker=dict(size=12, symbol="line-ew", color="black"),
)
st.plotly_chart(fig)

st.dataframe(df)
