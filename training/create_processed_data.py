import pandas as pd
import random

df = pd.read_csv("data/customers.csv")

premium_products = [
    "iPhone",
    "MacBook",
    "Apple Watch",
    "Luxury Watch",
    "Premium Membership"
]

active_products = [
    "Laptop",
    "Headphones",
    "Smart Watch",
    "Running Shoes",
    "Fitness Band"
]

budget_products = [
    "Discount Coupons",
    "Shoes",
    "Backpack",
    "T-Shirts",
    "Groceries"
]

products = []
categories = []
frequency = []
segments = []

for _, row in df.iterrows():

    income = row["Annual_Income"]
    spending = row["Spending_Score"]

    if income > 180000 and spending > 70:

        segment = "Premium"

        product = random.choice(
            premium_products
        )

        category = "Electronics"

        freq = random.randint(
            10,
            20
        )

    elif income > 120000 and spending > 50:

        segment = "Active"

        product = random.choice(
            active_products
        )

        category = "Lifestyle"

        freq = random.randint(
            5,
            12
        )

    else:

        segment = "Budget"

        product = random.choice(
            budget_products
        )

        category = "Budget"

        freq = random.randint(
            1,
            5
        )

    products.append(product)
    categories.append(category)
    frequency.append(freq)
    segments.append(segment)

df["Preferred_Product"] = products
df["Product_Category"] = categories
df["Purchase_Frequency"] = frequency
df["Customer_Segment"] = segments

df.to_csv(
    "data/processed_data.csv",
    index=False
)

print(
    "processed_data.csv updated"
)