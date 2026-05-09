import streamlit as st
from datetime import datetime
import requests
import pandas as pd

API_URL = "http://127.0.0.1:8000"


def analytics_tab():

    col1, col2 = st.columns(2)

    with col1:
        start_date = st.date_input(
            "Start date",
            datetime(2024, 8, 1)
        )

    with col2:
        end_date = st.date_input(
            "End date",
            datetime(2024, 8, 31)
        )

    payload = {
        "start_date": start_date.strftime("%Y-%m-%d"),
        "end_date": end_date.strftime("%Y-%m-%d")
    }

    response = requests.post(
        f"{API_URL}/analytics/",
        json=payload
    )

    response = response.json()

    df = pd.DataFrame({
        "Category": list(response.keys()),
        "Total Amount": [
            response[cat]["total"] for cat in response
        ],
        "Percentage": [
            response[cat]["percentage"] for cat in response
        ]
    })

    df_sorted = df.sort_values(
        by="Percentage",
        ascending=False
    )

    st.subheader("📊 Expense Breakdown by Category")
    st.markdown("Analyze your spending habits visually.")

    df_chart = df_sorted.set_index("Category")

    st.bar_chart(
        df_chart["Percentage"],
        use_container_width=True
    )
    
    df_sorted['Total Amount'] = (
    df_sorted['Total Amount']
    .astype(float)
    .map('{:,.2f}'.format)
    )

    df_sorted['Percentage'] = (
        df_sorted['Percentage']
        .astype(float)
        .map('{:.2f}%'.format)
    )
    

    st.dataframe(df_sorted, use_container_width=True)