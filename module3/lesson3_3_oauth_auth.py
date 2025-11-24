import streamlit as st
from authlib.integrations.requests_client import OAuth2Session

# Setup:
# 1. Go to Google Cloud Console (https://console.cloud.google.com)
# 2. Create a new project or select existing
# 3. Enable Google API service
# 4. Go to Google Auth Platform > Clients > Create Client
# 5. Add http://localhost:8501 to Authorized redirect URIs
# 6. Create .streamlit/secrets.toml with your credentials

st.set_page_config(page_title="OAuth Dashboard")


# OAuth configuration (store in st.secrets)
GOOGLE_CLIENT_ID = st.secrets["google"]["client_id"]
GOOGLE_CLIENT_SECRET = st.secrets["google"]["client_secret"]
REDIRECT_URI = st.secrets["google"]["redirect_uri"]

# Google OAuth endpoints
AUTHORIZE_URL = "https://accounts.google.com/o/oauth2/auth"
TOKEN_URL = "https://oauth2.googleapis.com/token"
USERINFO_URL = "https://www.googleapis.com/oauth2/v3/userinfo"

st.set_page_config(page_title="OAuth Dashboard")

# Initialize session state
if "user" not in st.session_state:
    st.session_state.user = None
if "token" not in st.session_state:
    st.session_state.token = None


def get_oauth_client():
    """Create OAuth2 session"""
    return OAuth2Session(
        client_id=GOOGLE_CLIENT_ID,
        client_secret=GOOGLE_CLIENT_SECRET,
        redirect_uri=REDIRECT_URI,
    )


def get_authorization_url():
    """Generate Google login URL"""
    client = get_oauth_client()
    uri, state = client.create_authorization_url(
        AUTHORIZE_URL, scope=["openid", "email", "profile"]
    )
    st.session_state.oauth_state = state
    return uri


def handle_callback(authorization_response: str):
    """Exchange auth code for token and get user info"""
    try:
        client = get_oauth_client()
        token = client.fetch_token(
            TOKEN_URL, authorization_response=authorization_response
        )
        st.session_state.token = token

        # Get user info
        resp = client.get(USERINFO_URL)
        user_info = resp.json()
        st.session_state.user = user_info
        return True
    except Exception as e:
        st.error(f"Authentication failed: {str(e)}")
        return False


# Check for OAuth callback
query_params = st.query_params
if "code" in query_params and st.session_state.user is None:
    auth_response = f"{REDIRECT_URI}?code={query_params['code']}"
    if handle_callback(auth_response):
        st.query_params.clear()
        st.rerun()

# Main app logic
if st.session_state.user is None:
    st.title("Secure Dashboard")
    st.write("Sign in with your Google account to continue")

    auth_url = get_authorization_url()
    st.link_button("Sign in with Google", auth_url)
else:
    user = st.session_state.user
    col1, col2 = st.columns([3, 1])

    with col1:
        st.title("Dashboard")
    with col2:
        st.write(f"**{user.get('name', 'User')}**")
        st.caption(user.get("email", ""))

        if st.button("Logout"):
            st.session_state.user = None
            st.session_state.token = None
            st.rerun()

    st.success(f"Welcome, {user.get('given_name', 'User')}!")
    st.write("Your protected dashboard content goes here.")

    # Example: Display user profile information
    with st.expander("Your Profile"):
        st.json(user)
