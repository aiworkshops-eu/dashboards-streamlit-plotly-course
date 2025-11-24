import hashlib

import streamlit as st

st.set_page_config(page_title="Secure Dashboard")

# User database (in production, use a real database)
USERS_DB = {
    "admin": {
        "password_hash": hashlib.sha256("admin123".encode()).hexdigest(),
        "role": "admin",
    },
    "viewer": {
        "password_hash": hashlib.sha256("viewer123".encode()).hexdigest(),
        "role": "viewer",
    },
}


def authenticate(username: str, password: str):
    if username in USERS_DB:
        user = USERS_DB[username]
        password_hash = hashlib.sha256(password.encode()).hexdigest()
        if user["password_hash"] == password_hash:
            return {"username": username, "role": user["role"]}
    return None


if "authenticated" not in st.session_state:
    st.session_state.authenticated = False


if not st.session_state.authenticated:
    st.title("🔒 Login")

    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        submit = st.form_submit_button("Login")

        if submit:
            user = authenticate(username, password)
            if user:
                st.session_state.authenticated = True
                st.session_state.user = user
                st.rerun()
            else:
                st.error("Invalid credentials")

else:
    # Show dashboard
    user = st.session_state.user

    col1, col2 = st.columns([3, 1])
    col1.title("📊 Dashboard")
    col2.write(f"**{user['username']}**")

    if col2.button("Logout"):
        st.session_state.authenticated = False
        st.rerun()

    # Dashboard content
    st.write("Welcome to your secure dashboard!")

    # Role-based content
    if user["role"] == "admin":
        st.subheader("Admin Section")
        st.write("Only admins can see this")
