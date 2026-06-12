import streamlit as st
import pandas as pd
import config

# -------------------------------
# LOAD DATA
# -------------------------------
def load_data():
    df = pd.read_csv(config.DATA_PATH)
    return df

# -------------------------------
# MAIN FUNCTION
# -------------------------------
def show_customer_profile():

    st.header("👤 Customer Profile Analysis")

    df = load_data()

    # Ensure cluster exists
    if "Cluster" not in df.columns:
        from sklearn.cluster import KMeans
        X = df[["Annual_Income", "Spending_Score"]]
        model = KMeans(n_clusters=3, random_state=42, n_init=10)
        df["Cluster"] = model.fit_predict(X)

    # -------------------------------
    # SELECT CUSTOMER
    # -------------------------------
    customer_id = st.selectbox("Select Customer ID", df["CustomerID"].unique())

    customer = df[df["CustomerID"] == customer_id].iloc[0]

    st.subheader("📌 Basic Details")
    st.write(customer)

    # -------------------------------
    # AI INSIGHTS
    # -------------------------------
    st.subheader("🧠 AI Insights")

    cluster = customer["Cluster"]

    # Churn logic (simple demo logic)
    if customer["Spending_Score"] < 40:
        churn_risk = "🔴 High Risk"
    elif customer["Spending_Score"] < 70:
        churn_risk = "🟡 Medium Risk"
    else:
        churn_risk = "🟢 Low Risk"

    st.write(f"📊 Cluster: {cluster}")
    st.write(f"⚠️ Churn Risk: {churn_risk}")

    # -------------------------------
    # BUSINESS RECOMMENDATION
    # -------------------------------
    st.subheader("🎯 Recommended Action")

    if cluster == 0:
        st.warning("Offer Discounts & Coupons")
    elif cluster == 1:
        st.success("Provide Premium Loyalty Program")
    else:
        st.info("Upsell & Cross-sell Products")

    # -------------------------------
    # SUMMARY METRICS
    # -------------------------------
    st.subheader("📊 Customer Segment Summary")

    st.dataframe(df.groupby("Cluster").mean(numeric_only=True))