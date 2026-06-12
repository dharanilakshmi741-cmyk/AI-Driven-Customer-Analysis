import pandas as pd
from sklearn.preprocessing import LabelEncoder

def preprocess_data(df):

    df = df.copy()
    df = df.dropna()

    # Encode Gender
    gender_encoder = LabelEncoder()
    df["Gender"] = gender_encoder.fit_transform(df["Gender"])

    # Encode City
    city_encoder = LabelEncoder()
    df["City"] = city_encoder.fit_transform(df["City"])

    return df, gender_encoder, city_encoder


# -------------------------------
# SAVE PROCESSED DATA
# -------------------------------
def save_processed_data(df, path="data/processed_data.csv"):
    df.to_csv(path, index=False)