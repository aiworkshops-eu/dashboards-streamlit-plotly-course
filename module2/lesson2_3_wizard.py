import pandas as pd
import plotly.express as px
import streamlit as st

st.title("⚙️ Dashboard Configuration Wizard")

if "step" not in st.session_state:
    st.session_state.step = 1
if "config" not in st.session_state:
    st.session_state.config = {}

# Progress bar
progress = st.session_state.step / 3
st.progress(progress)
st.write(f"Step {st.session_state.step} of 3")

st.divider()

# Step 1: Data Source
if st.session_state.step == 1:
    st.subheader("📊 Step 1: Choose Data Source")

    data_source = st.radio(
        "Select your data source",
        ["Sample Sales Data", "Sample Product Data", "Sample Time Series"],
        key="data_source",
    )

    st.info(f"Selected: {data_source}")

    if st.button("Next →"):
        st.session_state.config["data_source"] = data_source
        st.session_state.step = 2
        st.rerun()

# Step 2: Chart Type
elif st.session_state.step == 2:
    st.subheader("📈 Step 2: Choose Visualization")

    chart_type = st.selectbox(
        "Chart Type",
        ["Bar Chart", "Line Chart", "Pie Chart", "Scatter Plot"],
        key="chart_type",
    )

    color_scheme = st.selectbox(
        "Color Scheme",
        ["Default", "Blues", "Reds", "Greens", "Viridis"],
        key="color_scheme",
    )

    col1, col2 = st.columns(2)
    with col1:
        if st.button("← Back"):
            st.session_state.step = 1
            st.rerun()
    with col2:
        if st.button("Next →"):
            st.session_state.config["chart_type"] = chart_type
            st.session_state.config["color_scheme"] = color_scheme
            st.session_state.step = 3
            st.rerun()

# Step 3: Review & Generate
else:
    st.subheader("✨ Step 3: Your Dashboard")

    # Show configuration
    with st.expander("⚙️ Configuration"):
        for key, value in st.session_state.config.items():
            st.write(f"**{key.replace('_', ' ').title()}:** {value}")

    # Generate sample data based on choice
    if "sales" in st.session_state.config["data_source"].lower():
        df = pd.DataFrame(
            {
                "product": ["A", "B", "C", "D", "E"],
                "sales": [1200, 1900, 1500, 2100, 1800],
            }
        )
        x, y = "product", "sales"
    elif "product" in st.session_state.config["data_source"].lower():
        df = pd.DataFrame(
            {
                "category": ["Electronics", "Clothing", "Food", "Books"],
                "count": [45, 32, 28, 19],
            }
        )
        x, y = "category", "count"
    else:  # Time Series
        df = pd.DataFrame(
            {
                "month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
                "value": [100, 120, 115, 140, 155, 170],
            }
        )
        x, y = "month", "value"

    # Create chart based on config
    chart_type = st.session_state.config["chart_type"]
    color_scheme = st.session_state.config["color_scheme"]
    color = color_scheme if color_scheme != "Default" else None

    if "Bar" in chart_type:
        fig = px.bar(
            df,
            x=x,
            y=y,
            color=y if color else None,
            color_continuous_scale=color if color != "Default" else None,
        )
    elif "Line" in chart_type:
        fig = px.line(df, x=x, y=y, markers=True)
    elif "Pie" in chart_type:
        fig = px.pie(
            df,
            names=x,
            values=y,
            color_discrete_sequence=px.colors.sequential.Blues
            if color == "Blues"
            else None,
        )
    else:
        fig = px.scatter(
            df,
            x=x,
            y=y,
            size=y,
            color=y if color else None,
            color_continuous_scale=color if color != "Default" else None,
        )

    st.plotly_chart(fig, width="stretch")

    # Reset button
    if st.button("🔄 Start Over"):
        st.session_state.step = 1
        st.session_state.config = {}
        st.rerun()
