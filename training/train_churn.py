import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
import joblib
import config
import sys
import os

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, PROJECT_ROOT)

# Load data
df = pd.read_csv(config.DATA_PATH)

# Create dummy target (for demo project)
df["Churn"] = (df["Spending_Score"] < 40).astype(int)

X = df[["Age", "Annual_Income", "Spending_Score"]]
y = df["Churn"]

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=config.TEST_SIZE, random_state=config.RANDOM_STATE
)

# Train model
model = LogisticRegression()
model.fit(X_train, y_train)

# Save model
joblib.dump(model, config.MODEL_PATHS["churn"])

print("✅ Churn model trained and saved successfully")