import pandas as pd
import plotly.express as px
import streamlit as st

st.title("📤 CSV Upload & Visualize")

st.markdown("""
**Upload your CSV file** and create custom visualizations.
Your file should have **at least two columns**.
""")

# File uploader
uploaded_file = st.file_uploader("Choose a CSV file", type=["csv"])


if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    st.success(f"✅ Loaded {len(df)} rows and {len(df.columns)} columns")

    st.sidebar.header("Chart Configuration")

    # Get numeric and non-numeric columns
    numeric_cols = df.select_dtypes(include=["number"]).columns.tolist()
    all_cols = df.columns.tolist()

    if len(numeric_cols) >= 1 and len(all_cols) >= 2:
        chart_type = st.sidebar.selectbox("Chart Type", ["Line", "Bar", "Scatter"])

        x_col = st.sidebar.selectbox("X-axis", all_cols)
        y_col = st.sidebar.selectbox("Y-axis", numeric_cols)

        # Create chart based on selection
        if chart_type == "Line":
            fig = px.line(df, x=x_col, y=y_col, title=f"{y_col} by {x_col}")
        elif chart_type == "Bar":
            fig = px.bar(df, x=x_col, y=y_col, title=f"{y_col} by {x_col}")
        else:
            fig = px.scatter(
                df,
                x=x_col,
                y=y_col,
                title=f"{y_col} vs {x_col}",
            )

        st.plotly_chart(fig)
    else:
        st.error("Please upload a CSV with at least one numeric column")
else:
    st.info("👆 Upload a CSV file to get started")
