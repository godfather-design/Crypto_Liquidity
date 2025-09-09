import os

# Base directory (project root)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Paths
MODEL_PATH = os.path.join(BASE_DIR, "models", "best_model.pkl")
DATA_PATH = os.path.join(BASE_DIR, "data", "features.csv")
REPORTS_DIR = os.path.join(BASE_DIR, "reports")
LOGS_DIR = os.path.join(BASE_DIR, "logs")

# Streamlit App Config
APP_TITLE = "Cryptocurrency Liquidity Prediction"
APP_DESCRIPTION = """
This Streamlit app predicts cryptocurrency liquidity levels based on 
market features like trading volume, moving averages, and volatility.
"""
