import streamlit as st
import pandas as pd
import plotly.express as px

def show_dashboard():

    df = pd.read_csv(
        "data/processed_data.csv"
    )

    # ==========================
    # SIDEBAR FILTERS
    # ==========================

    st.sidebar.header(
        "🎯 Dashboard Filters"
    )

    city_filter = st.sidebar.multiselect(
        "City",
        df["City"].unique(),
        default=df["City"].unique()
    )

    segment_filter = st.sidebar.multiselect(
        "Customer Segment",
        df["Customer_Segment"].unique(),
        default=df["Customer_Segment"].unique()
    )

    membership_filter = st.sidebar.multiselect(
        "Membership Type",
        df["Membership_Type"].unique(),
        default=df["Membership_Type"].unique()
    )

    filtered_df = df[

        (df["City"].isin(city_filter))

        &

        (df["Customer_Segment"].isin(
            segment_filter
        ))

        &

        (df["Membership_Type"].isin(
            membership_filter
        ))

    ]

    # ==========================
    # HERO SECTION
    # ==========================

    st.markdown("""
    <div style="
    background:linear-gradient(
    135deg,#6366f1,#8b5cf6);
    padding:35px;
    border-radius:20px;
    margin-bottom:20px;
    ">

    <h1 style="
    color:white;
    margin-bottom:10px;
    ">
    🚀 AI Customer Intelligence Platform
    </h1>

    <p style="
    color:white;
    font-size:18px;
    ">
    Customer Analytics, Churn Prediction,
    Product Recommendation & AI Insights
    </p>

    </div>
    """, unsafe_allow_html=True)

    # ==========================
    # KPI CARDS
    # ==========================

    total_customers = len(
        filtered_df
    )

    avg_income = int(
        filtered_df[
            "Annual_Income"
        ].mean()
    )

    avg_customer_value = int(
        filtered_df[
            "Customer_Value"
        ].mean()
    )

    premium_customers = len(

        filtered_df[
            filtered_df[
                "Customer_Segment"
            ] == "Premium"
        ]

    )

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "👥 Customers",
        total_customers
    )

    col2.metric(
        "💰 Avg Income",
        f"₹{avg_income:,}"
    )

    col3.metric(
        "⭐ Customer Value",
        f"₹{avg_customer_value:,}"
    )

    col4.metric(
        "👑 Premium Customers",
        premium_customers
    )

    st.markdown("---")

    # ==========================
    # CHARTS
    # ==========================

    col1, col2 = st.columns(2)

    with col1:

        fig_value = px.scatter(

            filtered_df,

            x="Annual_Income",

            y="Customer_Value",

            color="Customer_Segment",

            size="Purchase_Frequency",

            hover_data=[
                "Preferred_Product"
            ],

            title="Customer Value Analysis"
        )

        st.plotly_chart(
            fig_value,
            use_container_width=True
        )

    with col2:

        membership_df = (

            filtered_df[
                "Membership_Type"
            ]

            .value_counts()

            .reset_index()
        )

        membership_df.columns = [
            "Membership",
            "Count"
        ]

        fig_membership = px.pie(

            membership_df,

            values="Count",

            names="Membership",

            title="Membership Distribution"
        )

        st.plotly_chart(
            fig_membership,
            use_container_width=True
        )

    st.markdown("---")

    # ==========================
    # PRODUCT ANALYSIS
    # ==========================

    col1, col2 = st.columns(2)

    with col1:

        product_df = (

            filtered_df[
                "Preferred_Product"
            ]

            .value_counts()

            .reset_index()
        )

        product_df.columns = [
            "Product",
            "Customers"
        ]

        fig_product = px.bar(

            product_df,

            x="Product",

            y="Customers",

            color="Customers",

            title="Most Preferred Products"
        )

        st.plotly_chart(
            fig_product,
            use_container_width=True
        )

    with col2:

        segment_df = (

            filtered_df[
                "Customer_Segment"
            ]

            .value_counts()

            .reset_index()
        )

        segment_df.columns = [
            "Segment",
            "Count"
        ]

        fig_segment = px.pie(

            segment_df,

            values="Count",

            names="Segment",

            title="Customer Segment Distribution"
        )

        st.plotly_chart(
            fig_segment,
            use_container_width=True
        )

    st.markdown("---")

    # ==========================
    # CUSTOMER SEARCH
    # ==========================

    st.subheader(
        "🔍 Customer Search"
    )

    customer_id = st.number_input(
        "Enter Customer ID",
        min_value=1,
        max_value=100,
        value=1
    )

    result = filtered_df[

        filtered_df[
            "CustomerID"
        ] == customer_id

    ]

    if len(result) > 0:

        st.dataframe(
            result,
            use_container_width=True
        )

    else:

        st.warning(
            "Customer not found"
        )

    st.markdown("---")

    # ==========================
    # TOP CUSTOMERS
    # ==========================

    st.subheader(
        "🏆 Top Premium Customers"
    )

    top_customers = (

        filtered_df

        .sort_values(
            "Customer_Value",
            ascending=False
        )

        .head(10)

    )

    st.dataframe(
        top_customers,
        use_container_width=True
    )

    st.markdown("---")

    # ==========================
    # DOWNLOAD REPORT
    # ==========================

    csv = filtered_df.to_csv(
        index=False
    )

    st.download_button(
        "📥 Download Executive Report",
        csv,
        "dashboard_report.csv",
        "text/csv"
    )