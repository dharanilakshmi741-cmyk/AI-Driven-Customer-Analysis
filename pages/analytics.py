import streamlit as st
import pandas as pd
import plotly.express as px

def show_analytics():

    st.title("📊 Advanced Customer Analytics")

    df = pd.read_csv(
        "data/processed_data.csv"
    )

    # ==========================
    # FILTERS
    # ==========================

    st.sidebar.header(
        "🎯 Analytics Filters"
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
    # INSIGHTS
    # ==========================

    st.info(
        f"""
        Customers Analysed: {len(filtered_df)}

        Average Customer Value:
        ₹{int(filtered_df['Customer_Value'].mean()):,}

        Average Purchase Frequency:
        {round(filtered_df['Purchase_Frequency'].mean(),1)}

        Most Popular Product:
        {filtered_df['Preferred_Product'].mode()[0]}
        """
    )

    st.markdown("---")

    # ==========================
    # CHARTS
    # ==========================

    col1, col2 = st.columns(2)

    with col1:

        fig_income = px.scatter(

            filtered_df,

            x="Annual_Income",

            y="Customer_Value",

            color="Customer_Segment",

            size="Purchase_Frequency",

            hover_data=[
                "Preferred_Product",
                "Membership_Type"
            ],

            title="Income vs Customer Value"
        )

        st.plotly_chart(
            fig_income,
            use_container_width=True
        )

    with col2:

        fig_purchase = px.histogram(

            filtered_df,

            x="Purchase_Frequency",

            color="Customer_Segment",

            title="Purchase Frequency Analysis"
        )

        st.plotly_chart(
            fig_purchase,
            use_container_width=True
        )

    st.markdown("---")

    # ==========================
    # CATEGORY ANALYSIS
    # ==========================

    col1, col2 = st.columns(2)

    with col1:

        category_df = (

            filtered_df[
                "Product_Category"
            ]

            .value_counts()

            .reset_index()
        )

        category_df.columns = [
            "Category",
            "Customers"
        ]

        fig_category = px.bar(

            category_df,

            x="Category",

            y="Customers",

            color="Customers",

            title="Product Category Analysis"
        )

        st.plotly_chart(
            fig_category,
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

            names="Segment",

            values="Count",

            title="Customer Segment Analysis"
        )

        st.plotly_chart(
            fig_segment,
            use_container_width=True
        )

    st.markdown("---")

    # ==========================
    # MEMBERSHIP ANALYSIS
    # ==========================

    col1, col2 = st.columns(2)

    with col1:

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

            names="Membership",

            values="Count",

            title="Membership Analysis"
        )

        st.plotly_chart(
            fig_membership,
            use_container_width=True
        )

    with col2:

        fig_last_purchase = px.histogram(

            filtered_df,

            x="Last_Purchase_Days",

            color="Customer_Segment",

            title="Last Purchase Analysis"
        )

        st.plotly_chart(
            fig_last_purchase,
            use_container_width=True
        )

    st.markdown("---")

    # ==========================
    # TOP CUSTOMERS
    # ==========================

    st.subheader(
        "🏆 Top Valuable Customers"
    )

    top_value = (

        filtered_df

        .sort_values(
            "Customer_Value",
            ascending=False
        )

        .head(10)

    )

    st.dataframe(
        top_value,
        use_container_width=True
    )

    st.markdown("---")

    st.subheader(
        "⭐ Most Active Customers"
    )

    active_customers = (

        filtered_df

        .sort_values(
            "Purchase_Frequency",
            ascending=False
        )

        .head(10)

    )

    st.dataframe(
        active_customers,
        use_container_width=True
    )