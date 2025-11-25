import os

import streamlit as st


class Config:
    """Application configuration"""

    APP_NAME = "Production Dashboard"
    VERSION = "1.0.0"
    ENV = os.getenv("ENVIRONMENT", "development")

    @staticmethod
    def get_secret(key: str, default=None):
        """Get secret from st.secrets or environment"""
        try:
            return st.secrets[key]
        except Exception:
            return os.getenv(key, default)


config = Config()
