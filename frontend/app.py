import streamlit as st
from add_update_ui import add_update_tab
from analytics_ui import analytics_tab
from analytics_by_month import analytics_months_tab

# PAGE CONFIG
st.set_page_config(
    page_title="Expense Tracking System",
    page_icon="📊",
    layout="wide"
)

# CUSTOM CSS
st.markdown("""
<style>

/* Main App Background */
.stApp {
    background: linear-gradient(to right, #f5edff, #efe4ff);
    color: #4b0082;
}

/* Main Container */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Headers */
h1, h2, h3 {
    color: #6a0dad;
    font-weight: bold;
}

/* Tabs */
.stTabs [data-baseweb="tab"] {
    background-color: #e9d5ff;
    color: #6b21a8;
    border-radius: 12px;
    margin-right: 8px;
    padding: 10px 20px;
    font-size: 16px;
    font-weight: 600;
}

.stTabs [aria-selected="true"] {
    background-color: #c084fc;
    color: white;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(to right, #c084fc, #a855f7);
    color: white;
    border: none;
    border-radius: 12px;
    font-weight: bold;
    height: 45px;
    transition: 0.3s;
}

.stButton > button:hover {
    background: linear-gradient(to right, #a855f7, #9333ea);
    color: white;
}

/* Inputs */
.stTextInput input,
.stNumberInput input,
.stDateInput input,
textarea {
    background-color: white !important;
    color: #4b0082 !important;
    border-radius: 10px !important;
    border: 2px solid #d8b4fe !important;
}

/* Selectbox */
.stSelectbox div[data-baseweb="select"] {
    background-color: white;
    border-radius: 10px;
    border: 2px solid #d8b4fe;
}

/* Metric Cards */
[data-testid="metric-container"] {
    background: #ffffff;
    border: 1px solid #e9d5ff;
    padding: 20px;
    border-radius: 18px;
    box-shadow: 0px 4px 12px rgba(168, 85, 247, 0.15);
}

/* Tables */
[data-testid="stDataFrame"] {
    background-color: white;
    border-radius: 16px;
    padding: 10px;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: #f3e8ff;
}

</style>
""", unsafe_allow_html=True)

# TITLE
st.title("💸Expense Tracking System")

# TABS
tab1, tab2, tab3 = st.tabs([
    "➕ Add Expense",
    "📊 Analytics",
    "📅 Monthly Analytics"
])

with tab1:
    add_update_tab()

with tab2:
    analytics_tab()

with tab3:
    analytics_months_tab()