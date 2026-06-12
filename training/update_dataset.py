import pandas as pd
import random

df = pd.read_csv("data/processed_data.csv")

last_purchase = []
total_purchase = []
customer_value = []
membership = []

for _, row in df.iterrows():

    segment = row["Customer_Segment"]

    if segment == "Premium":

        last_purchase.append(
            random.randint(1,30)
        )

        total_purchase.append(
            random.randint(50,150)
        )

        customer_value.append(
            random.randint(
                100000,
                500000
            )
        )

        membership.append(
            random.choice(
                ["Gold","Platinum"]
            )
        )

    elif segment == "Active":

        last_purchase.append(
            random.randint(10,60)
        )

        total_purchase.append(
            random.randint(20,70)
        )

        customer_value.append(
            random.randint(
                50000,
                150000
            )
        )

        membership.append(
            random.choice(
                ["Silver","Gold"]
            )
        )

    else:

        last_purchase.append(
            random.randint(30,180)
        )

        total_purchase.append(
            random.randint(1,30)
        )

        customer_value.append(
            random.randint(
                10000,
                50000
            )
        )

        membership.append(
            "Silver"
        )

df["Last_Purchase_Days"] = last_purchase

df["Total_Purchases"] = total_purchase

df["Customer_Value"] = customer_value

df["Membership_Type"] = membership

df.to_csv(
    "data/processed_data.csv",
    index=False
)

print(
    "Dataset Updated Successfully"
)