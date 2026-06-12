import plotly.express as px

# -----------------------
# INCOME DISTRIBUTION
# -----------------------
def income_distribution(df):
    fig = px.histogram(df, x="Annual_Income", nbins=20,
                       title="Income Distribution")
    return fig

# -----------------------
# SPENDING DISTRIBUTION
# -----------------------
def spending_distribution(df):
    fig = px.histogram(df, x="Spending_Score", nbins=20,
                       title="Spending Score Distribution")
    return fig

# -----------------------
# SCATTER CLUSTERS
# -----------------------
def cluster_scatter(df):
    fig = px.scatter(
        df,
        x="Annual_Income",
        y="Spending_Score",
        color="Cluster",
        title="Customer Segments"
    )
    return fig