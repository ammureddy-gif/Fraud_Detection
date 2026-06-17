import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATABASE_PATH = os.path.join(BASE_DIR, "database", "fraud.db")

SECRET_KEY = "securepay_ai_secret_key"

MODEL_PATH = os.path.join(
    BASE_DIR,
    "ml_model",
    "fraud_model.pkl"
)