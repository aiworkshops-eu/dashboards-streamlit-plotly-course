import streamlit as st

main_page = st.Page("home.py", title="Home")
sales_page = st.Page("sales.py", title="Sales Report")
inventory_page = st.Page("inventory.py", title="Product inventory")

pg = st.navigation([main_page, sales_page, inventory_page])

pg.run()
