import streamlit as st
from datetime import datetime
import requests
import pandas as pd
import plotly.express as px

API_URL = "http://127.0.0.1:8000"


def analytics_tab():

    st.subheader("📊 Expense Analytics")

    col1, col2 = st.columns(2)

    with col1:
        start_date = st.date_input(
            "Start Date",
            datetime(2024, 8, 1)
        )

    with col2:
        end_date = st.date_input(
            "End Date",
            datetime(2024, 12, 31)
        )

    # BUTTON
    generate = st.button("Generate Analytics")

    # RUN ONLY WHEN BUTTON CLICKED
    if generate:

        payload = {
            "start_date": start_date.strftime("%Y-%m-%d"),
            "end_date": end_date.strftime("%Y-%m-%d")
        }

        response = requests.post(
            f"{API_URL}/analytics/",
            json=payload
        )

        response = response.json()

        # CHECK IF EMPTY
        if not response:
            st.warning("No data available for selected dates.")
            return

        df = pd.DataFrame({
            "Category": list(response.keys()),
            "Total Amount": [
                response[cat]["total"] for cat in response
            ],
            "Percentage": [
                response[cat]["percentage"] for cat in response
            ]
        })

        # KPI CARDS
        total_spent = df["Total Amount"].sum()

        avg_spent = total_spent / len(df)

        top_category = df.loc[
            df["Total Amount"].idxmax()
        ]["Category"]

        total_categories = len(df)

        m1, m2, m3, m4 = st.columns(4)

        m1.metric("💸 Total Spent", f"₹{total_spent:,.0f}")
        m2.metric("📈 Average", f"₹{avg_spent:,.0f}")
        m3.metric("🏆 Top Category", top_category)
        m4.metric("📂 Categories", total_categories)

        st.divider()

        c1, c2 = st.columns(2)

        # BAR CHART
        with c1:

            st.subheader("📊 Spend Share (%)")

            fig_bar = px.bar(
                df,
                x="Category",
                y="Percentage",
                color="Category",
                text_auto=True
            )

            fig_bar.update_layout(
                paper_bgcolor="#ede9fe",
                plot_bgcolor="#ddd6fe",
                font_color="#4b0082",
                title_font_color="#6a0dad",
                height=400
            )

            st.plotly_chart(
                fig_bar,
                use_container_width=True
            )

        # DONUT CHART
        with c2:

            st.subheader("🥧 Category Distribution")

            fig_pie = px.pie(
                df,
                names="Category",
                values="Total Amount",
                hole=0.6
            )

            fig_pie.update_layout(
                paper_bgcolor="#ede9fe",
                plot_bgcolor="#ddd6fe",
                font_color="#4b0082",
                title_font_color="#6a0dad",
                height=400
            )

            st.plotly_chart(
                fig_pie,
                use_container_width=True
            )

        # LINE CHART
        st.subheader("📈 Expense Trend")

        fig_line = px.line(
            df,
            x="Category",
            y="Total Amount",
            markers=True
        )

        fig_line.update_layout(
            paper_bgcolor="#ede9fe",
            plot_bgcolor="#ddd6fe",
            font_color="#4b0082",
            title_font_color="#6a0dad",
            height=450
        )

        st.plotly_chart(
            fig_line,
            use_container_width=True
        )

        # TABLE
        st.subheader("📋 Expense Breakdown")

        st.dataframe(
            df,
            use_container_width=True
        )