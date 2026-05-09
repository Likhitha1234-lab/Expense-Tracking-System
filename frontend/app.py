import streamlit as st
from add_update_ui import add_update_tab
from analytics_ui import analytics_tab
from analytics_by_month import analytics_months_tab

# Page Configuration
st.set_page_config(
    page_title="Expense Management System",
    page_icon="💜",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>

/* Main Background */
.stApp {
    background: linear-gradient(to right, #f3e8ff, #ede9fe);
}

/* Title */
h1 {
    color: #5b21b6;
    text-align: center;
    font-weight: bold;
    padding-bottom: 10px;
}

/* Tabs */
.stTabs [data-baseweb="tab"] {
    background-color: #ede9fe;
    color: #5b21b6;
    font-size: 18px;
    border-radius: 12px;
    padding: 10px 20px;
    margin-right: 5px;
    font-weight: 600;
}

.stTabs [aria-selected="true"] {
    background-color: #c4b5fd;
    color: white;
}

/* Buttons */
.stButton > button {
    background-color: #7c3aed;
    color: white;
    border-radius: 12px;
    border: none;
    height: 45px;
    width: 100%;
    font-size: 16px;
    font-weight: bold;
    transition: 0.3s;
}

.stButton > button:hover {
    background-color: #6d28d9;
    color: white;
}

/* Input Boxes */
.stTextInput input,
.stNumberInput input,
.stDateInput input,
textarea {
    border-radius: 10px !important;
    border: 2px solid #d8b4fe !important;
}

/* Select Box */
.stSelectbox div[data-baseweb="select"] {
    border-radius: 10px;
    border: 2px solid #d8b4fe;
}

/* Tables */
[data-testid="stTable"] {
    background-color: white;
    border-radius: 12px;
    padding: 10px;
}

/* Dataframe */
[data-testid="stDataFrame"] {
    background-color: white;
    border-radius: 12px;
    padding: 10px;
}

/* Cards / Containers */
div.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Subheaders */
h2, h3 {
    color: #6d28d9;
}

/* Success Message */
.stSuccess {
    border-radius: 10px;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #ede9fe;
}

</style>
""", unsafe_allow_html=True)

# Main Title
st.title("💜 Expense Management System")

# Tabs
tab1, tab2, tab3 = st.tabs([
    "➕ Add / Update",
    "📊 Analytics",
    "📅 Monthly Analytics"
])

# Tab Contents
with tab1:
    add_update_tab()

with tab2:
    analytics_tab()

with tab3:
    analytics_months_tab()