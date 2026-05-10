# Expense Management System

A full-stack Expense Management System developed using **Streamlit**, **FastAPI**, and **MySQL** for tracking, managing, and analyzing daily expenses.

---

# Features

## Add & Update Expenses

* Add daily expenses
* Update existing expenses
* Categorize expenses
* Add notes for each expense
* Automatic date-wise expense fetching

---

## Analytics By Category

* Analyze expenses between custom date ranges
* Category-wise expense breakdown
* Percentage-wise spending analysis
* Interactive bar charts
* Expense summary tables
* Donut charts and line graphs

---

## Analytics By Months

* Month-wise expense tracking
* Monthly expense visualization
* Dynamic monthly bar charts
* Monthly trend comparison
* Monthly expense summary tables

---

# Tech Stack

## Frontend

* Streamlit

## Backend

* FastAPI
* Uvicorn

## Database

* MySQL

## Python Libraries

* Pandas
* Requests
* Pydantic
* Plotly
* MySQL Connector

---

# Project Structure

```text
project-expense-tracking/
│
├── backend/
│   ├── server.py
│   ├── db_helper.py
│   ├── logging_setup.py
│   └── server.log
│
├── frontend/
│   ├── app.py
│   ├── add_update_ui.py
│   ├── analytics_ui.py
│   └── analytics_by_month.py
│
├── images/
│   ├── dashboard.png
│   ├── analytics.png
│   └── monthly.png
│
├── tests/
│
├── requirements.txt
└── README.md
```

---

# Installation & Setup

## Clone Repository

```bash
git clone <repository-url>
cd project-expense-tracking
```

---

## Create Virtual Environment

```bash
python -m venv venv
```

### Activate Virtual Environment (Windows)

```bash
venv\Scripts\activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Database Setup

## Create Database

```sql
CREATE DATABASE expense_manager;
```

---

## Create Expenses Table

```sql
USE expense_manager;

CREATE TABLE expenses (
    id INT AUTO_INCREMENT PRIMARY KEY,
    expense_date DATE,
    amount FLOAT,
    category VARCHAR(100),
    notes VARCHAR(255)
);
```

---

# Running The Project

## Start Backend Server

Navigate to backend folder:

```bash
cd backend
```

Run FastAPI server:

```bash
uvicorn server:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

---

## Start Frontend

Open another terminal.

Navigate to frontend folder:

```bash
cd frontend
```

Run Streamlit app:

```bash
streamlit run app.py
```

Frontend URL:

```text
http://localhost:8501
```

---

# API Endpoints

## Get Expenses By Date

```http
GET /expenses/{expense_date}
```

---

## Add/Update Expenses

```http
POST /expenses/{expense_date}
```

---

## Analytics By Category

```http
POST /analytics/
```

Example Request Body:

```json
{
    "start_date": "2024-08-01",
    "end_date": "2024-08-31"
}
```

---

## Analytics By Months

```http
GET /monthly_analytics/
```

---

# Screenshots

## 🏠 Add/Update Expenses

![Dashboard](images/dashboard.png)

* Dynamic expense form
* Date-wise expense management

---

## 📊 Analytics By Category

![Analytics](images/analytics.png)

* Percentage-based category analysis
* Expense comparison charts
* Interactive donut chart and line graph

---

## 📅 Analytics By Months

![Monthly Analytics](images/monthly.png)

* Month-wise expense visualization
* Monthly bar chart analytics
* Monthly trend comparison

---

# Future Enhancements

* User Authentication
* Budget Tracking
* Expense Deletion
* PDF/CSV Export
* Cloud Deployment
* Docker Support
* CI/CD Integration

---
