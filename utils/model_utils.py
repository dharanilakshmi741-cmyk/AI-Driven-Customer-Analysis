import joblib
import os

# -------------------------------
# SAVE MODEL
# -------------------------------
def save_model(model, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    joblib.dump(model, path)

# -------------------------------
# LOAD MODEL
# -------------------------------
def load_model(path):
    return joblib.load(path)