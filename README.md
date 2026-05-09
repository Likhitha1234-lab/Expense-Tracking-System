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

---

## Analytics By Months

* Month-wise expense tracking
* Monthly expense visualization
* Dynamic monthly bar charts
* Ascending month order analytics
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
* MySQL Connector

---

# Project Structure

```text id="v3mfxr"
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
│   ├── analytics_by_category.py
│   └── analytics_by_month.py
│
├── tests/
│
├── requirements.txt
└── README.md
```

---

# Installation & Setup

## Clone Repository

```bash id="i0ynx0"
git clone <repository-url>
cd project-expense-tracking
```

---

## Create Virtual Environment

```bash id="yztgmx"
python -m venv venv
```

### Activate Virtual Environment (Windows)

```bash id="5jljlwm"
venv\Scripts\activate
```

---

## Install Dependencies

```bash id="58t7iu"
pip install -r requirements.txt
```

---

# Database Setup

## Create Database

```sql id="z8n9r8"
CREATE DATABASE expense_manager;
```

---

## Create Expenses Table

```sql id="tjlwm8"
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

```bash id="p5t7yn"
cd backend
```

Run FastAPI server:

```bash id="4njjlwm"
uvicorn server:app --reload
```

Backend URL:

```text id="1rgkpi"
http://127.0.0.1:8000
```

---

## Start Frontend

Open another terminal.

Navigate to frontend folder:

```bash id="jjlwm5"
cd frontend
```

Run Streamlit app:

```bash id="bhjlwm"
streamlit run app.py
```

Frontend URL:

```text id="5yjlwm"
http://localhost:8501
```

---

# API Endpoints

## Get Expenses By Date

```http id="jlwm8s"
GET /expenses/{expense_date}
```

---

## Add/Update Expenses

```http id="jlwmq2"
POST /expenses/{expense_date}
```

---

## Analytics By Category

```http id="1e1g2w"
POST /analytics/
```

Example Request Body:

```json id="jlwm9u"
{
    "start_date": "2024-08-01",
    "end_date": "2024-08-31"
}
```

---

## Analytics By Months

```http id="7jlwmq"
GET /monthly_analytics/
```

---

# Screenshots

## Add/Update Expenses

* Dynamic expense form
* Date-wise expense management

## Analytics By Category

* Percentage-based category analysis
* Expense comparison charts

## Analytics By Months

* Month-wise expense visualization
* Monthly bar chart analytics

---

# Future Enhancements

* User Authentication
* Budget Tracking
* Expense Deletion
* Pie Charts
* PDF/CSV Export
* Cloud Deployment
* Docker Support
* CI/CD Integration

---

# Author

Likhitha N

---

# License

This project is developed for educational and learning purposes.
