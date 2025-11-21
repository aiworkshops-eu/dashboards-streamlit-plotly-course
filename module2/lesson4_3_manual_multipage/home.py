import streamlit as st

st.set_page_config(page_title="Business Dashboard", page_icon="📊", layout="wide")

st.title("📊 Business Analytics Dashboard")
st.markdown("### Welcome to your analytics platform")

st.info("👈 Select a page from the sidebar to get started")

# Overview metrics
col1, col2, col3 = st.columns(3)
col1.metric("Total Revenue", "$1.2M", "+12%")
col2.metric("Active Users", "45,230", "+5%")
col3.metric("Conversion Rate", "3.2%", "-0.1%")

st.divider()

st.markdown("""
### Available Dashboards

**📈 Sales Analysis**
- Revenue trends and forecasts
- Product performance breakdown
- Regional sales comparison

**📦 Inventory Management**
- Stock levels and alerts
- Product turnover rates
- Reorder recommendations

**👥 Customer Insights**
- User behavior analytics
- Cohort analysis
- Customer segmentation
""")
