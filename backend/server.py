from fastapi   import FastAPI,HTTPException
from datetime import date
import db_helper
from typing import List
from pydantic import BaseModel

class Expense(BaseModel):
    expense_date: date
    amount: float
    category: str
    notes: str
    
class DateRange(BaseModel):
    start_date: date
    end_date: date

app=FastAPI()
@app.get("/expenses/{expense_date}",response_model=List[Expense])
def get_expenses(expense_date: date):
    expenses = db_helper.fetch_expenses_for_date(str(expense_date))
    if expenses is None:
        raise HTTPException(status_code=500, detail="No analytics data found for the given date range")
    return expenses

@app.post("/expenses/{expense_date}")
def add_or_update_expense(expense_date: date,expenses:List[Expense]):
    db_helper.delete_expenses_for_date(str(expense_date))
    for expense in expenses:
        db_helper.insert_expense(str(expense_date),expense.amount,expense.category,expense.notes)
    return {"message":"Expenses added/updated successfully"}

@app.post("/analytics/")
def get_analytics(date_range: DateRange):
    data = db_helper.fetch_expense_summary(
        str(date_range.start_date),
        str(date_range.end_date)
    )

    if data is None:
        raise HTTPException(
            status_code=500,
            detail="No analytics data found for the given date range"
        )
    total=sum(row["total"] for row in data)
    
    breakdown={}
    for row in data:
        percentage=(row['total']/total)*100 if total!=0 else 0
        breakdown[row['category']]={
            "total":row['total'],
            "percentage":percentage
        }
        
        
    return breakdown

@app.get("/monthly_analytics/")
def monthly_analytics():

    data = db_helper.fetch_monthly_summary()

    return data