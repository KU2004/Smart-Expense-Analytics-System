def analyze(df):

    category = df.groupby('Category')['Amount'].sum()
    monthly = df.groupby('Month')['Amount'].sum()
    place = df.groupby('Place')['Amount'].sum()
    expense_type = df.groupby('Expense_Type')['Amount'].sum()
    user = df.groupby('User_ID')['Amount'].sum()

    return category, monthly, place, expense_type, user