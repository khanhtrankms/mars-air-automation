import os
from dotenv import load_dotenv

env = os.getenv("TEST_ENV", "local")
load_dotenv(f".env.{env}")

class Config:
    """Configuration class to load environment variables."""

    BASE_URL = os.getenv("BASE_URL", "http://localhost:8000")

class Paths:
    """Class to manage file paths for the automation."""

    ROOT = os.path.dirname(os.path.abspath(__file__))
    LOGS = os.path.join(ROOT, "logs")
    DATA = os.path.join(ROOT, "data")
    DRIVERS = os.path.join(ROOT, "drivers")
