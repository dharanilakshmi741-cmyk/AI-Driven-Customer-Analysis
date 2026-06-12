import pandas as pd

# -----------------------
# LOAD DATA SAFELY
# -----------------------
def load_csv(path):
    try:
        return pd.read_csv(path)
    except Exception as e:
        print("Error loading file:", e)
        return None

# -----------------------
# BASIC INFO
# -----------------------
def dataset_info(df):
    return {
        "rows": len(df),
        "columns": len(df.columns),
        "missing_values": df.isnull().sum().sum()
    }