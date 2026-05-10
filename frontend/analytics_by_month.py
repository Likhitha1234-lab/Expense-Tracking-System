import streamlit as st
import requests
import pandas as pd
import plotly.express as px

API_URL = "http://127.0.0.1:8000"


def analytics_months_tab():

    st.subheader("📅 Monthly Analytics")

    response = requests.get(
        f"{API_URL}/monthly_analytics/"
    )

    data = response.json()

    df = pd.DataFrame(data)

    df = df.rename(columns={
        "month": "Month",
        "total": "Total Spent"
    })

    # TWO COLUMNS
    col1, col2 = st.columns(2)

    # LINE CHART
    with col1:

        st.subheader("📈 Monthly Trend")

        fig_line = px.line(
            df,
            x="Month",
            y="Total Spent",
            markers=True
        )

        fig_line.update_layout(
            paper_bgcolor="#ede9fe",
            plot_bgcolor="#ddd6fe",
            font_color="#4b0082",
            height=400
        )

        st.plotly_chart(
            fig_line,
            use_container_width=True
        )

    # BAR CHART
    with col2:

        st.subheader("📊 Monthly Comparison")

        fig_bar = px.bar(
            df,
            x="Month",
            y="Total Spent",
            color="Month",
            text_auto=True
        )

        fig_bar.update_layout(
            paper_bgcolor="#ede9fe",
            plot_bgcolor="#ddd6fe",
            font_color="#4b0082",
            height=400,
            showlegend=False
        )

        st.plotly_chart(
            fig_bar,
            use_container_width=True
        )

    # TABLE
    st.subheader("📋 Monthly Breakdown")

    st.dataframe(
        df,
        use_container_width=True
    )