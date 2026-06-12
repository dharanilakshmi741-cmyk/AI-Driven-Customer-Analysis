import streamlit as st
import pandas as pd
import plotly.express as px
from sklearn.cluster import KMeans
import config
from utils.preprocessing import preprocess_data

# -------------------------------
# LOAD DATA
# -------------------------------
def load_data():
    df = pd.read_csv(config.DATA_PATH)
    return df

# -------------------------------
# MAIN FUNCTION
# -------------------------------
def show_segmentation():

    st.header("📊 Customer Segmentation (K-Means Clustering)")

    # Load dataset
    df = load_data()

    st.subheader("📁 Raw Dataset Preview")
    st.dataframe(df)

    # -------------------------------
    # PREPROCESS DATA (IMPORTANT FIX)
    # -------------------------------
    df_processed, gender_enc, city_enc = preprocess_data(df.copy())

    # -------------------------------
    # FEATURE SELECTION
    # -------------------------------
    X = df_processed[[
        "Age",
        "Annual_Income",
        "Spending_Score",
        "Gender",
        "City"
    ]]

    # -------------------------------
    # SELECT K VALUE
    # -------------------------------
    st.subheader("⚙️ Model Configuration")

    k = st.slider("Select Number of Clusters (K)", 2, 8, 3)

    # -------------------------------
    # TRAIN KMEANS MODEL
    # -------------------------------
    model = KMeans(n_clusters=k, random_state=42, n_init=10)
    df_processed["Cluster"] = model.fit_predict(X)

    st.success("✅ Clustering Completed Successfully!")

    # -------------------------------
    # VISUALIZATION (MAIN GRAPH)
    # -------------------------------
    st.subheader("📍 Customer Segments Visualization")

    fig = px.scatter(
        df_processed,
        x="Annual_Income",
        y="Spending_Score",
        color="Cluster",
        size="Age",
        hover_data=["Gender", "City"],
        title="Customer Segments (Income vs Spending Score)"
    )

    st.plotly_chart(fig, use_container_width=True)

    # -------------------------------
    # CLUSTER ANALYSIS
    # -------------------------------
    st.subheader("📌 Cluster Insights (Mean Values)")

    cluster_summary = df_processed.groupby("Cluster").mean(numeric_only=True)
    st.dataframe(cluster_summary)

    # -------------------------------
    # BUSINESS INTERPRETATION
    # -------------------------------
    st.subheader("💡 Business Interpretation")

    for i in sorted(df_processed["Cluster"].unique()):

        cluster_data = df_processed[df_processed["Cluster"] == i]

        st.markdown(f"""
        ### 🟢 Cluster {i}

        - 👥 Customers: {len(cluster_data)}
        - 💰 Avg Income: ₹{cluster_data['Annual_Income'].mean():.0f}
        - 🛒 Avg Spending Score: {cluster_data['Spending_Score'].mean():.0f}
        - 👨‍👩‍👧 Gender Distribution: 
            - Male: {sum(cluster_data['Gender']==1)}
            - Female: {sum(cluster_data['Gender']==0)}
        """)