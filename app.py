# =========================
# app.py
# =========================

import streamlit as st
from streamlit_option_menu import option_menu

from pages import dashboard
from pages import analytics
from pages import churn_prediction
from pages import insights
from pages import recommendation

# ================= PAGE CONFIG =================

st.set_page_config(
    page_title="AI Customer Intelligence",
    page_icon="🚀",
    layout="wide"
)

# ================= LOAD CSS =================

def load_css():

    with open("assets/style.css") as f:

        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

load_css()

# ================= HIDE STREAMLIT MULTIPAGE =================

hide_pages = """
<style>
[data-testid="stSidebarNav"] {
    display: none;
}
</style>
"""

st.markdown(
    hide_pages,
    unsafe_allow_html=True
)

# ================= SIDEBAR =================

with st.sidebar:

    st.markdown("""
    <div style='
        text-align:center;
        padding-top:20px;
        padding-bottom:30px;
    '>

    <h1 style='
        font-size:42px;
        font-weight:800;
        color:white;
        margin-bottom:0;
    '>
        🤖 AI Customer
    </h1>

    <p style='
        color:#94a3b8;
        font-size:18px;
    '>
        Intelligence Platform
    </p>

    </div>
    """, unsafe_allow_html=True)

    selected = option_menu(
        menu_title=None,
        options=[
            "Dashboard",
            "Customer Analytics",
            "Churn Prediction",
            "AI Insights",
            "Recommendations"
        ],
        icons=[
            "speedometer2",
            "bar-chart",
            "graph-up-arrow",
            "robot",
            "stars"
        ],
        default_index=0,
        styles={
            "container": {
                "background-color": "transparent",
            },

            "icon": {
                "color": "white",
                "font-size": "20px"
            },

            "nav-link": {
                "font-size": "18px",
                "margin": "10px",
                "border-radius": "14px",
                "padding": "12px",
                "--hover-color": "#312e81",
            },

            "nav-link-selected": {
                "background":
                "linear-gradient(90deg,#7c3aed,#2563eb)",
            },
        }
    )

# ================= NAVIGATION =================

if selected == "Dashboard":

    dashboard.show_dashboard()

elif selected == "Customer Analytics":

    analytics.show_analytics()

elif selected == "Churn Prediction":

    churn_prediction.show_churn()

elif selected == "AI Insights":

    insights.show_insights()

elif selected == "Recommendations":

    recommendation.show_recommendations()