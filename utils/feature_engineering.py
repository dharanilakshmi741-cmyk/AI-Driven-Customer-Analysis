def create_features(df):

    df = df.copy()

    # Income category
    df["Income_Level"] = df["Annual_Income"].apply(
        lambda x: "High" if x > 700000 else "Medium" if x > 300000 else "Low"
    )

    # Spending category
    df["Spending_Level"] = df["Spending_Score"].apply(
        lambda x: "High" if x > 70 else "Medium" if x > 40 else "Low"
    )

    return df