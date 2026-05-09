import csv
import io
from fastapi import FastAPI, UploadFile, File, HTTPException
from bson import ObjectId
from database import expense_collection, logs_collection
from models import ExpenseSchema
from datetime import datetime

app = FastAPI(title="Smart Expense Tracker")

# Convert MongoDB data to JSON format
def expense_helper(expense) -> dict:
    return {
        "id": str(expense["_id"]),
        "title": expense["title"],
        "amount": expense["amount"],
        "category": expense["category"],
        "date": expense.get("date"),
    }

async def log_event(action: str, details: str):
    await logs_collection.insert_one({
        "action": action,
        "details": details,
        "timestamp": datetime.now()
    })

@app.post("/expenses/")
async def add_expense(expense: ExpenseSchema):
    new_expense = await expense_collection.insert_one(expense.model_dump())
    created = await expense_collection.find_one({"_id": new_expense.inserted_id})
    await log_event("ADD", f"Created expense: {expense.title}")
    return expense_helper(created)

@app.get("/expenses/")
async def get_all_expenses():
    expenses = []
    async for e in expense_collection.find():
        expenses.append(expense_helper(e))
    return expenses

@app.delete("/expenses/{id}")
async def delete_expense(id: str):
    result = await expense_collection.delete_one({"_id": ObjectId(id)})
    if result.deleted_count:
        await log_event("DELETE", f"Deleted ID: {id}")
        return {"message": "Deleted successfully"}
    raise HTTPException(status_code=404, detail="Not found")

@app.post("/upload-csv/")
async def upload_csv(file: UploadFile = File(...)):
    content = await file.read()
    decoded = content.decode('utf-8')
    reader = csv.DictReader(io.StringIO(decoded))
    
    for row in reader:
        await expense_collection.insert_one({
            "title": row["title"],
            "amount": float(row["amount"]),
            "category": row["category"],
            "date": datetime.now()
        })
    return {"message": "CSV data uploaded and saved"}