import pandas as pd
import plotly.express as px
import streamlit as st

st.title("🔢 Sales Counter with History")

if "sales_history" not in st.session_state:
    st.session_state.sales_history = []
if "total_sales" not in st.session_state:
    st.session_state.total_sales = 0

st.subheader("Record New Sale")
col1, col2 = st.columns([3, 1])

with col1:
    sale_amount = st.number_input(
        "Sale Amount ($)", min_value=0.0, value=100.0, step=10.0
    )

with col2:
    st.write("")
    st.write("")
    if st.button("➕ Add Sale", width="stretch"):
        st.session_state.sales_history.append(sale_amount)
        st.session_state.total_sales += sale_amount
        st.success(f"Added ${sale_amount:.2f}")

st.divider()
col1, col2, col3 = st.columns(3)
col1.metric("Total Sales", f"${st.session_state.total_sales:,.2f}")
col2.metric("Number of Sales", len(st.session_state.sales_history))
if len(st.session_state.sales_history) > 0:
    avg = st.session_state.total_sales / len(st.session_state.sales_history)
    col3.metric("Average Sale", f"${avg:,.2f}")


if len(st.session_state.sales_history) > 0:
    df = pd.DataFrame(
        {
            "Sale #": range(1, len(st.session_state.sales_history) + 1),
            "Amount": st.session_state.sales_history,
        }
    )

    fig = px.bar(df, x="Sale #", y="Amount", title="Sales History", text_auto=True)
    st.plotly_chart(fig, width="stretch")

    # Reset button
    if st.button("🔄 Reset All Data"):
        st.session_state.sales_history = []
        st.session_state.total_sales = 0
        st.rerun()
else:
    st.info("No sales recorded yet. Add your first sale above!")
