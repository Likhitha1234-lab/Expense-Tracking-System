import streamlit as st
import requests
import pandas as pd

API_URL = "http://127.0.0.1:8000"


def analytics_months_tab():

    response = requests.get(
        f"{API_URL}/monthly_analytics/"
    )

    data = response.json()

    df = pd.DataFrame(data)

    df = df.rename(columns={
        "month": "Month Name",
        "total": "Total"
    })

    df_chart = df.set_index("Month Name")
    st.subheader("📅 Monthly Expense Overview")
    st.markdown("Track monthly spending trends.")

    st.bar_chart(
        df_chart["Total"],
        width="stretch"
    )

    df["Total"] = df["Total"].astype(float).map("{:.2f}".format)

    st.dataframe(df, use_container_width=True)