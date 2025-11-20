import pandas as pd
import plotly.graph_objects as go
import streamlit as st
from plotly.subplots import make_subplots

st.title("📈 Revenue vs Orders Analysis")

df = pd.DataFrame(
    {
        "month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
        "revenue": [45000, 52000, 48000, 61000, 68000, 72000],
        "orders": [450, 520, 470, 580, 650, 690],
    }
)

st.sidebar.header("Chart Options")
show_revenue = st.sidebar.checkbox("Show Revenue", value=True)
show_orders = st.sidebar.checkbox("Show Orders", value=True)

fig = make_subplots(specs=[[{"secondary_y": True}]])

if show_revenue:
    fig.add_trace(
        go.Bar(
            x=df["month"], y=df["revenue"], name="Revenue ($)", marker_color="lightblue"
        ),
        secondary_y=False,
    )

if show_orders:
    fig.add_trace(
        go.Scatter(
            x=df["month"],
            y=df["orders"],
            name="Orders",
            mode="lines+markers",
            line=dict(color="red", width=3),
            marker=dict(size=10),
        ),
        secondary_y=True,
    )


fig.update_xaxes(title_text="Month")
fig.update_yaxes(title_text="Revenue ($)", secondary_y=False)
fig.update_yaxes(title_text="Number of Orders", secondary_y=True)

fig.update_layout(
    title="Revenue and Order Volume Comparison",
    height=500,
    hovermode="x unified",
)

st.plotly_chart(fig)

correlation = df["revenue"].corr(df["orders"])
st.metric("Revenue-Orders Correlation", f"{correlation:.3f}")
st.caption("Correlation close to 1 indicates strong positive relationship")
