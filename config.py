# config.py

APP_TITLE = "AI Customer Intelligence Platform"

DATA_PATH = "data/customers.csv"
PROCESSED_DATA_PATH = "data/processed_data.csv"

MODEL_PATHS = {
    "kmeans": "models/kmeans.pkl",
    "churn": "models/churn_model.pkl",
    "recommendation": "models/recommendation_model.pkl"
}

RANDOM_STATE = 42
TEST_SIZE = 0.2