import pandas as pd
import config

df = pd.read_csv(config.DATA_PATH)

def assign_recommendation(row):

    if row["Spending_Score"] < 40:
        return "Discount Offers"
    elif row["Spending_Score"] < 70:
        return "Upsell Products"
    else:
        return "Premium Membership"

df["Recommendation"] = df.apply(assign_recommendation, axis=1)

df.to_csv("data/processed_data.csv", index=False)

print("✅ Recommendation data prepared and saved")