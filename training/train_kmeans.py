import pandas as pd
from sklearn.cluster import KMeans
import joblib
import config

# Load data
df = pd.read_csv(config.DATA_PATH)

# Features for clustering
X = df[["Age", "Annual_Income", "Spending_Score"]]

# Train model
model = KMeans(n_clusters=3, random_state=42, n_init=10)
model.fit(X)

# Save model
joblib.dump(model, config.MODEL_PATHS["kmeans"])

print("✅ KMeans model trained and saved successfully")