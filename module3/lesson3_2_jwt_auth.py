import time
from datetime import datetime, timedelta

import jwt
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Secure JWT Dashboard")


SECRET_KEY = "your-secret-key"  # Use st.secrets in production
TOKEN_EXPIRY_HOURS = 24


def create_token(username: str, role: str) -> str:
    """Create JWT token"""
    payload = {
        "username": username,
        "role": role,
        "exp": datetime.now() + timedelta(hours=TOKEN_EXPIRY_HOURS),
    }
    return jwt.encode(payload, SECRET_KEY, algorithm="HS256")


def verify_token(token: str):
    """Verify JWT token"""
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None


def set_auth_cookie(token: str):
    """Set authentication cookie via JavaScript"""
    max_age = TOKEN_EXPIRY_HOURS * 3600
    js = f"""
    <script>
        document.cookie = "jwt_token={token}; path=/; max-age={max_age}; SameSite=Strict";
    </script>
    """
    components.html(js, height=0)


def clear_auth_cookie():
    """Clear authentication cookie via JavaScript"""
    js = """
    <script>
        document.cookie = "jwt_token=; path=/; max-age=0; SameSite=Strict";
    </script>
    """
    components.html(js, height=0)


def get_token_from_cookie() -> str | None:
    """Read JWT token from cookie using st.context.cookies"""
    cookies = st.context.cookies
    token = cookies.get("jwt_token")
    if not token and "jwt_token" in st.session_state:
        token = st.session_state["jwt_token"]
    return token


# Check for existing token in cookie
token = get_token_from_cookie()
user_data = verify_token(token) if token else None

# Login or Dashboard
if not user_data:
    st.title("Login")

    with st.form("login"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        submit = st.form_submit_button("Login")

        if submit and username == "admin" and password == "admin123":
            token = create_token(username, "admin")
            set_auth_cookie(token)
            st.session_state["jwt_token"] = token
            time.sleep(0.5)
            st.rerun()
else:
    st.title(f"Welcome, {user_data['username']}!")

    if st.button("Logout"):
        clear_auth_cookie()
        st.session_state["jwt_token"] = None
        time.sleep(0.5)
        st.rerun()

    st.write("Protected dashboard content")
    st.info("Your session persists across page reloads via cookies.")
