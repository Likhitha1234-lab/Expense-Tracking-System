import mysql.connector
from contextlib import contextmanager
from logging_setup import setup_logger

logger = setup_logger('db_helper')


@contextmanager
def get_db_cursor(commit=False):
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="LikhiPrajju@2",
        database="expense_manager"
    )

    cursor = connection.cursor(dictionary=True)
    yield cursor

    if commit:
        connection.commit()

    cursor.close()
    connection.close()


def fetch_expenses_for_date(expense_date):
    logger.info(f"Fetching expenses for date: {expense_date}")
    with get_db_cursor() as cursor:
        cursor.execute(
            "SELECT * FROM expenses WHERE expense_date = %s",
            (expense_date,)
        )
        expenses = cursor.fetchall()
        return expenses


def delete_expenses_for_date(expense_date):
    logger.info(f"Deleting expenses for date: {expense_date}")
    with get_db_cursor(commit=True) as cursor:
        cursor.execute(
            "DELETE FROM expenses WHERE expense_date = %s",
            (expense_date,)
        )


def insert_expense(expense_date, amount, category, notes):
    logger.info(f"Inserting expense: {expense_date}, {amount}, {category}, {notes}")
    with get_db_cursor(commit=True) as cursor:
        cursor.execute(
            """
            INSERT INTO expenses (expense_date, amount, category, notes)
            VALUES (%s, %s, %s, %s)
            """,
            (expense_date, amount, category, notes)
        )

def fetch_expense_summary(start_date,end_date):
    logger.info(f"Fetching expense summary from start:{start_date} to end:{end_date}")
    with get_db_cursor() as cursor:
        cursor.execute(
            """
            SELECT category,SUM(amount) as total
            FROM expenses
            where expense_date between %s and %s
            group by category;
            """,
            (start_date,end_date)
        )
        data=cursor.fetchall()
        return data
    
def fetch_monthly_summary():

    logger.info("Fetching monthly expense summary")

    with get_db_cursor() as cursor:

        cursor.execute(
            """
            SELECT 
                MONTH(expense_date) AS month_number,
                DATE_FORMAT(expense_date, '%M') AS month,
                SUM(amount) AS total
            FROM expenses
            GROUP BY month_number, month
            ORDER BY month_number
            """
        )

        data = cursor.fetchall()

        return data
        

