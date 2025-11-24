# tracker.py
import json
from datetime import datetime

DATA_FILE = "data.json"

# Load data
def load_data():
    try:
        with open(DATA_FILE, "r") as file:
            return json.load(file)
    except:
        return {"expenses": []}

# Save data
def save_data(data):
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)

# Add expense
def add_expense(amount, category, note=""):
    data = load_data()
    expense = {
        "id": int(datetime.now().timestamp()),
        "amount": amount,
        "category": category,
        "note": note,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M")
    }
    data["expenses"].append(expense)
    save_data(data)
    return expense

# List all expenses
def list_expenses():
    data = load_data()
    return data["expenses"]

# Total expenses
def total_expenses():
    data = load_data()
    return sum(e["amount"] for e in data["expenses"])