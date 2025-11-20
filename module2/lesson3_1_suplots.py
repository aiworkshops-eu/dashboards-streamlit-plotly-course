import plotly.graph_objects as go
import streamlit as st
from plotly.subplots import make_subplots

st.title("📊 Executive Sales Dashboard")

# Sample data
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
sales = [1200, 1900, 1500, 2100, 2400, 2800]
costs = [800, 1100, 950, 1300, 1500, 1700]
profit = [s - c for s, c in zip(sales, costs)]

categories = ["Electronics", "Clothing", "Food", "Books"]
revenue = [45000, 32000, 28000, 19000]

fig = make_subplots(
    rows=2,
    cols=2,
    subplot_titles=(
        "Monthly Sales Trend",
        "Profit Analysis",
        "Revenue by Category",
        "Sales vs Costs",
    ),
    specs=[
        [{"type": "scatter"}, {"type": "bar"}],
        [{"type": "bar"}, {"type": "scatter"}],
    ],
)

# Top-left: Line chart for sales trend
fig.add_trace(
    go.Scatter(
        x=months,
        y=sales,
        mode="lines+markers",
        name="Sales",
        line=dict(color="blue", width=3),
    ),
    row=1,
    col=1,
)


# Top-right: Bar chart for profit
fig.add_trace(
    go.Bar(x=months, y=profit, name="Profit", marker_color="green"), row=1, col=2
)

# Bottom-left: Bar chart for categories
fig.add_trace(
    go.Bar(x=categories, y=revenue, name="Revenue", marker_color="orange"), row=2, col=1
)

# Bottom-right: Sales vs Costs comparison
fig.add_trace(
    go.Scatter(
        x=months, y=sales, mode="lines+markers", name="Sales", line=dict(color="blue")
    ),
    row=2,
    col=2,
)
fig.add_trace(
    go.Scatter(
        x=months, y=costs, mode="lines+markers", name="Costs", line=dict(color="red")
    ),
    row=2,
    col=2,
)

fig.update_layout(
    height=700,
    showlegend=True,
    title_text="Comprehensive Sales Overview",
    title_font_size=20,
)

# Display
st.plotly_chart(fig)

st.divider()
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Sales", f"${sum(sales):,}")
col2.metric("Total Costs", f"${sum(costs):,}")
col3.metric("Total Profit", f"${sum(profit):,}")
col4.metric("Profit Margin", f"{sum(profit) / sum(sales) * 100:.1f}%")
