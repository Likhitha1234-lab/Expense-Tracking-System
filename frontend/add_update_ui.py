import streamlit as st
from datetime import datetime
import requests

API_URL = "http://127.0.0.1:8000"

def add_update_tab():
    selected_date = st.date_input(
    "Enter Date",
    value=datetime(2024, 8, 1)
)
    selected_date_str = selected_date.strftime("%Y-%m-%d")

    # Fetch expenses automatically
    response = requests.get(f"{API_URL}/expenses/{selected_date_str}")

    if response.status_code == 200:
        existing_expenses = response.json()
    else:
        existing_expenses = []
        st.error("Failed to fetch expenses")

    # Categories
    categories = [
        "Rent",
        "Food",
        "Shopping",
        "Entertainment",
        "Other"
    ]

    # Expense Form
    with st.form(key=f"expense_form_{selected_date_str}"):

        # Table Headers
        col1, col2, col3 = st.columns(3)

        with col1:
            st.subheader("Amount")

        with col2:
            st.subheader("Category")

        with col3:
            st.subheader("Notes")

        # 5 Expense Rows
        for i in range(5):

            # Existing expense data
            if i < len(existing_expenses):

                amount = existing_expenses[i]["amount"]
                category = existing_expenses[i]["category"]
                notes = existing_expenses[i]["notes"]

            else:

                amount = 0.0
                category = "Shopping"
                notes = ""

            col1, col2, col3 = st.columns(3)

            # Amount
            with col1:
                st.number_input(
                    "Amount",
                    min_value=0.0,
                    step=1.0,
                    value=float(amount),
                    key=f"amount_{selected_date_str}_{i}",
                    label_visibility="collapsed"
                )

            # Category
            with col2:
                st.selectbox(
                    "Category",
                    options=categories,
                    index=categories.index(category),
                    key=f"category_{selected_date_str}_{i}",
                    label_visibility="collapsed"
                )

            # Notes
            with col3:
                st.text_input(
                    "Notes",
                    value=notes,
                    key=f"notes_{selected_date_str}_{i}",
                    label_visibility="collapsed"
                )

        # Submit Button
        submit_button = st.form_submit_button("💾 Save Expenses")

        # Save Expenses
        if submit_button:

            updated_expenses = []

            for i in range(5):

                amount = st.session_state[f"amount_{selected_date_str}_{i}"]
                category = st.session_state[f"category_{selected_date_str}_{i}"]
                notes = st.session_state[f"notes_{selected_date_str}_{i}"]

                # Skip empty rows
                if amount > 0:

                    updated_expenses.append({
                        "amount": float(amount),
                        "category": str(category),
                        "notes": str(notes),
                        "expense_date": selected_date_str
                    })

            try:

                response = requests.post(
                    f"{API_URL}/expenses/{selected_date_str}",
                    json=updated_expenses
                )

                if response.status_code in [200, 201]:

                    st.success("Expenses updated successfully!")

                else:

                    st.error(f"Failed to update expenses: {response.text}")

            except Exception as e:

                st.error(f"Error: {e}")
