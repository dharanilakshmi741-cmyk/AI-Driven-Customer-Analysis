import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

def show_churn():

    st.title("📉 AI Customer Churn Prediction")

    df = pd.read_csv(
        "data/processed_data.csv"
    )

    st.markdown("---")

    col1, col2, col3 = st.columns(3)

    with col1:

        age = st.number_input(
            "Age",
            min_value=18,
            max_value=70,
            value=30
        )

    with col2:

        income = st.number_input(
            "Annual Income",
            min_value=100000,
            max_value=1200000,
            value=500000
        )

    with col3:

        spending = st.slider(
            "Spending Score",
            1,
            100,
            50
        )

    st.markdown("---")

    if st.button("Predict Churn"):

        # =============================
        # Similar Customers
        # =============================

        similar = df[

            (df["Age"].between(
                age-3,
                age+3
            ))

            &

            (df["Annual_Income"].between(
                income-100000,
                income+100000
            ))

            &

            (df["Spending_Score"].between(
                spending-10,
                spending+10
            ))

        ]

        if len(similar) == 0:

            st.warning(
                "No similar customers found."
            )

            return

        # =============================
        # Metrics
        # =============================

        avg_last_purchase = int(
            similar[
                "Last_Purchase_Days"
            ].mean()
        )

        avg_frequency = round(
            similar[
                "Purchase_Frequency"
            ].mean(),
            1
        )

        avg_value = int(
            similar[
                "Customer_Value"
            ].mean()
        )

        membership = (
            similar[
                "Membership_Type"
            ]
            .mode()[0]
        )

        # =============================
        # Churn Score Logic
        # =============================

        churn_score = 0

        if avg_last_purchase > 90:
            churn_score += 40

        elif avg_last_purchase > 45:
            churn_score += 20

        if avg_frequency < 5:
            churn_score += 30

        elif avg_frequency < 10:
            churn_score += 15

        if spending < 40:
            churn_score += 30

        elif spending < 60:
            churn_score += 15

        churn_score = min(
            churn_score,
            100
        )

        # =============================
        # Risk Level
        # =============================

        if churn_score >= 70:

            risk = "High Risk"

        elif churn_score >= 40:

            risk = "Medium Risk"

        else:

            risk = "Low Risk"

        # =============================
        # Churn Gauge
        # =============================

        st.subheader(
            "🎯 Churn Probability"
        )

        gauge = go.Figure(
            go.Indicator(
                mode="gauge+number",
                value=churn_score,
                title={
                    "text":
                    "Churn Probability %"
                },
                gauge={
                    "axis": {
                        "range":[0,100]
                    }
                }
            )
        )

        st.plotly_chart(
            gauge,
            use_container_width=True
        )

        # =============================
        # Report
        # =============================

        report_df = pd.DataFrame({

            "Age":[age],

            "Income":[income],

            "Spending Score":[spending],

            "Risk":[risk],

            "Churn Score":[
                f"{churn_score}%"
            ]
        })

        st.subheader(
            "📋 Prediction Report"
        )

        st.dataframe(
            report_df,
            use_container_width=True
        )

        # =============================
        # Similar Customers
        # =============================

        st.subheader(
            "👥 Similar Customers"
        )

        st.dataframe(
            similar,
            use_container_width=True
        )

        # =============================
        # Frequent Products
        # =============================

        st.subheader(
            "🛒 Frequently Purchased Products"
        )

        products = (

            similar[
                "Preferred_Product"
            ]

            .value_counts()

            .head(5)

            .reset_index()

        )

        products.columns = [
            "Product",
            "Customers"
        ]

        st.dataframe(
            products,
            use_container_width=True
        )

        fig = px.bar(
            products,
            x="Product",
            y="Customers",
            color="Customers",
            title="Most Purchased Products"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        # =============================
        # AI Insights
        # =============================

        st.subheader(
            "🤖 AI Insights"
        )

        st.success(
            f"""
            Customer Risk Level : {risk}

            Average Purchase Frequency : {avg_frequency}

            Average Customer Value : ₹{avg_value:,}

            Membership Type : {membership}

            Average Last Purchase : {avg_last_purchase} days ago

            Churn analysis generated
            using behavioral customer data.
            """
        )

        # =============================
        # Retention Strategy
        # =============================

        st.subheader(
            "🎯 Retention Strategy"
        )

        if risk == "High Risk":

            st.error(
                """
                Offer discounts,
                cashback rewards,
                and personalized promotions.
                """
            )

        elif risk == "Medium Risk":

            st.warning(
                """
                Improve engagement
                using loyalty programs
                and email campaigns.
                """
            )

        else:

            st.success(
                """
                Customer is loyal.

                Recommend premium
                products and upselling.
                """
            )

        # =============================
        # Download Report
        # =============================

        csv = report_df.to_csv(
            index=False
        )

        st.download_button(
            "📥 Download Report",
            csv,
            "churn_report.csv",
            "text/csv"
        )