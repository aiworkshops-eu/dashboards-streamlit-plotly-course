import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


@dataclass
class AppConfig:
    """Application configuration"""

    APP_TITLE: str = "Sales Dashboard"
    LAYOUT: str = "wide"

    LOW_STOCK_THRESHOLD: int = 100
    HIGH_VALUE_THRESHOLD: float = 10000.0


config = AppConfig()

DEBUG = os.getenv("DEBUG", "False").lower() == "true"
DATA_PATH = os.getenv("DATA_PATH", "./data")
