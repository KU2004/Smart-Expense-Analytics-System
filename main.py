from src.data_generator import generate_data
from src.preprocessing import preprocess
from src.analysis import analyze
from src.model import train_model, predict
from src.utils import save_plot
import matplotlib.pyplot as plt

# Generate data
df = generate_data()

# Preprocess
df = preprocess(df)

# Analysis
category, monthly, place, expense_type, user = analyze(df)

print("\n📊 Category-wise Spending:\n", category)
print("\n📈 Monthly Trend:\n", monthly)

# ML Model
model = train_model(monthly)
future = predict(model, monthly)

print("\n🔮 Future Prediction:", future)

# =====================
# VISUALIZATION SAVE
# =====================

# Category Chart
fig1 = plt.figure()
category.plot(kind='bar', title="Category Spending")
save_plot(fig1, "category.png")

# Monthly Trend
fig2 = plt.figure()
monthly.plot(kind='line', title="Monthly Trend")
save_plot(fig2, "monthly.png")

# Place Chart
fig3 = plt.figure()
place.plot(kind='bar', title="City Spending")
save_plot(fig3, "place.png")

# Expense Type
fig4 = plt.figure()
expense_type.plot(kind='pie', autopct='%1.1f%%', title="Need vs Want")
save_plot(fig4, "type.png")

print("\n✅ Charts saved in outputs/charts/")