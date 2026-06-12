# =========================
# pages/insights.py
# =========================

import streamlit as st
import pandas as pd
import plotly.express as px

def show_insights():

    st.title("🤖 AI Business Insights")

    st.markdown("---")

    # ================= LOAD DATA =================

    df = pd.read_csv(
        "data/processed_data.csv"
    )

    # ================= KPI SECTION =================

    total_customers = len(df)

    avg_income = round(
        df["Annual_Income"].mean(),
        0
    )

    avg_spending = round(
        df["Spending_Score"].mean(),
        0
    )

    top_city = df.groupby(
        "City"
    )["Annual_Income"].mean().idxmax()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Customers",
        total_customers
    )

    col2.metric(
        "Avg Income",
        f"₹{avg_income:,.0f}"
    )

    col3.metric(
        "Avg Spending",
        avg_spending
    )

    col4.metric(
        "Top City",
        top_city
    )

    st.markdown("---")

    # ================= EXECUTIVE SUMMARY =================

    st.subheader(
        "📋 Executive Summary"
    )

    st.success(
        f"""
        • Total Customers Analysed: {total_customers}

        • Average Income: ₹{avg_income:,.0f}

        • Average Spending Score: {avg_spending}

        • Highest Revenue Contribution: {top_city}

        • High-income customers contribute significantly
          to overall revenue generation.

        • Customers aged between 25-40 years show
          the highest engagement and spending patterns.
        """
    )

    st.markdown("---")

    # ================= CUSTOMER SEGMENTS =================

    st.subheader(
        "👥 Customer Segmentation"
    )

    premium = len(
        df[
            (df["Annual_Income"] > 80000)
            &
            (df["Spending_Score"] > 70)
        ]
    )

    active = len(
        df[
            (df["Annual_Income"] > 50000)
            &
            (df["Spending_Score"] > 50)
        ]
    )

    budget = len(df) - premium - active

    segment_df = pd.DataFrame({

        "Segment": [
            "Premium",
            "Active",
            "Budget"
        ],

        "Customers": [
            premium,
            active,
            budget
        ]
    })

    st.dataframe(
        segment_df,
        use_container_width=True
    )

    fig_segment = px.pie(
        segment_df,
        values="Customers",
        names="Segment",
        title="Customer Segmentation Analysis"
    )

    st.plotly_chart(
        fig_segment,
        use_container_width=True
    )

    st.markdown("---")

    # ================= TOP SPENDING CUSTOMERS =================

    st.subheader(
        "🏆 Top Spending Customers"
    )

    top_customers = df.sort_values(
        by="Spending_Score",
        ascending=False
    ).head(10)

    st.dataframe(
        top_customers,
        use_container_width=True
    )

    st.markdown("---")

    # ================= CITY INSIGHTS =================

    st.subheader(
        "🏙 City Insights"
    )

    city_df = df.groupby(
        "City"
    ).agg({

        "Annual_Income": "mean",

        "Spending_Score": "mean"

    }).reset_index()

    st.dataframe(
        city_df,
        use_container_width=True
    )

    fig_city = px.bar(
        city_df,
        x="City",
        y="Annual_Income",
        color="City",
        title="Average Income by City"
    )

    st.plotly_chart(
        fig_city,
        use_container_width=True
    )

    st.markdown("---")

    # ================= CUSTOMER AGE ANALYSIS =================

    st.subheader(
        "📈 Customer Age Analysis"
    )

    fig_age = px.histogram(
        df,
        x="Age",
        nbins=20,
        color="Gender",
        title="Customer Age Distribution"
    )

    st.plotly_chart(
        fig_age,
        use_container_width=True
    )

    st.markdown("---")

    # ================= CHURN INSIGHTS =================

    st.subheader(
        "📉 Churn Risk Insights"
    )

    high_risk = len(
        df[
            df["Spending_Score"] < 40
        ]
    )

    medium_risk = len(
        df[
            (df["Spending_Score"] >= 40)
            &
            (df["Spending_Score"] < 60)
        ]
    )

    low_risk = len(
        df[
            df["Spending_Score"] >= 60
        ]
    )

    churn_df = pd.DataFrame({

        "Risk Category": [
            "High Risk",
            "Medium Risk",
            "Low Risk"
        ],

        "Customers": [
            high_risk,
            medium_risk,
            low_risk
        ]
    })

    st.dataframe(
        churn_df,
        use_container_width=True
    )

    fig_churn = px.bar(
        churn_df,
        x="Risk Category",
        y="Customers",
        color="Risk Category",
        title="Customer Risk Distribution"
    )

    st.plotly_chart(
        fig_churn,
        use_container_width=True
    )

    st.markdown("---")

    # ================= AI RECOMMENDATIONS =================

    st.subheader(
        "🧠 AI Business Recommendations"
    )

    st.info(
        """
        1. Focus marketing campaigns on high-income customers.

        2. Introduce loyalty programs for medium-risk customers.

        3. Provide personalized recommendations to increase spending.

        4. Target customers aged 25–40 with premium products.

        5. Improve customer retention through exclusive offers.
        """
    )

    st.markdown("---")

    # ================= FINAL EXECUTIVE REPORT =================

    st.subheader(
        "📑 Executive Report"
    )

    report_df = pd.DataFrame({

        "Metric": [

            "Total Customers",

            "Average Income",

            "Average Spending",

            "Top Revenue City",

            "Premium Customers",

            "High Risk Customers"
        ],

        "Value": [

            total_customers,

            avg_income,

            avg_spending,

            top_city,

            premium,

            high_risk
        ]
    })

    st.dataframe(
        report_df,
        use_container_width=True
    )

    csv = report_df.to_csv(
        index=False
    )

    st.download_button(
        "📥 Download Executive Report",
        csv,
        "executive_report.csv",
        "text/csv"
    )