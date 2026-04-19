import pandas as pd
import numpy as np
import os

def generate_data(num_records=5000):
    np.random.seed(42)

    categories = ['Food', 'Rent', 'Travel', 'Shopping', 'Bills', 'Entertainment']
    payment_methods = ['Cash', 'Card', 'UPI']
    places = ['Mumbai', 'Pune', 'Delhi', 'Bangalore', 'Hyderabad']
    expense_type = ['Need', 'Want']

    data = {
        "User_ID": np.random.randint(1001, 1050, num_records),
        "Date": pd.date_range(start="2024-01-01", periods=num_records),
        "Category": np.random.choice(categories, num_records),
        "Amount": np.random.randint(100, 5000, num_records),
        "Payment_Method": np.random.choice(payment_methods, num_records),
        "Place": np.random.choice(places, num_records),
        "Expense_Type": np.random.choice(expense_type, num_records)
    }

    df = pd.DataFrame(data)

    os.makedirs("data", exist_ok=True)
    df.to_csv("data/expenses.csv", index=False)

    print(f"✅ Generated {num_records} records!")

    return df