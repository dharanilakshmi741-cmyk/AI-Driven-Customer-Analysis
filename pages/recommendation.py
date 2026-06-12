import streamlit as st
import pandas as pd
import plotly.express as px

def show_recommendations():

    st.title("🛍 AI Product Recommendation Engine")

    df = pd.read_csv(
        "data/processed_data.csv"
    )

    st.markdown("---")

    # ==========================
    # INPUTS
    # ==========================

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

    if st.button(
        "Generate Recommendations"
    ):

        # ==========================
        # SEGMENT DETECTION
        # ==========================

        if spending >= 75:

            segment = "Premium"

        elif spending >= 50:

            segment = "Active"

        else:

            segment = "Budget"

        # ==========================
        # SIMILAR CUSTOMERS
        # ==========================

        similar = df[

            (df["Age"].between(
                age - 3,
                age + 3
            ))

            &

            (df["Annual_Income"].between(
                income - 100000,
                income + 100000
            ))

            &

            (df["Spending_Score"].between(
                spending - 10,
                spending + 10
            ))

            &

            (df["Customer_Segment"]
             == segment)

        ]

        if len(similar) == 0:

            st.warning(
                "No similar customers found."
            )

            return

        # ==========================
        # CUSTOMER SUMMARY
        # ==========================

        avg_value = int(

            similar[
                "Customer_Value"
            ].mean()

        )

        avg_frequency = round(

            similar[
                "Purchase_Frequency"
            ].mean(),
            1

        )

        membership = (

            similar[
                "Membership_Type"
            ]

            .mode()[0]

        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Similar Customers",
            len(similar)
        )

        col2.metric(
            "Avg Customer Value",
            f"₹{avg_value:,}"
        )

        col3.metric(
            "Purchase Frequency",
            avg_frequency
        )

        st.markdown("---")

        # ==========================
        # RECOMMENDED PRODUCTS
        # ==========================

        product_df = (

            similar[
                "Preferred_Product"
            ]

            .value_counts()

            .head(5)

            .reset_index()

        )

        product_df.columns = [
            "Recommended Product",
            "Customers"
        ]

        st.subheader(
            "🎯 Recommended Products"
        )

        st.dataframe(
            product_df,
            use_container_width=True
        )

        fig = px.bar(

            product_df,

            x="Recommended Product",

            y="Customers",

            color="Customers",

            title="Recommended Products Analysis"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.markdown("---")

        # ==========================
        # TOP SIMILAR CUSTOMERS
        # ==========================

        st.subheader(
            "👥 Top Similar Customers"
        )

        display_df = similar[

            [
                "CustomerID",
                "Age",
                "Annual_Income",
                "Preferred_Product",
                "Customer_Segment",
                "Membership_Type"
            ]

        ].head(5)

        st.dataframe(
            display_df,
            use_container_width=True
        )

        st.markdown("---")

        # ==========================
        # AI INSIGHTS
        # ==========================

        st.subheader(
            "🤖 AI Insights"
        )

        st.success(
            f"""
            Customer Segment: {segment}

            Most Common Membership:
            {membership}

            Average Customer Value:
            ₹{avg_value:,}

            Average Purchase Frequency:
            {avg_frequency}

            Recommendations are generated
            from customers with similar
            demographics and spending behaviour.
            """
        )

        st.markdown("---")

        # ==========================
        # DOWNLOAD REPORT
        # ==========================

        csv = product_df.to_csv(
            index=False
        )

        st.download_button(
            "📥 Download Recommendation Report",
            csv,
            "recommendation_report.csv",
            "text/csv"
        )