# ==============================
# FIX MODULE IMPORT ERROR
# ==============================
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# ==============================
# IMPORT LIBRARIES
# ==============================
import streamlit as st
import pandas as pd
import plotly.express as px
from src.preprocessing import preprocess
from src.analysis import analyze

# ==============================
# PAGE CONFIG
# ==============================
st.set_page_config(
    page_title="Smart Expense Analytics",
    layout="wide",
    page_icon="💰"
)

# ==============================
# CUSTOM UI
# ==============================
st.markdown("""
<style>
.main {
    background-color: #f5f7fa;
}
h1, h2, h3 {
    color: #1f2937;
}
</style>
""", unsafe_allow_html=True)

# ==============================
# LOAD DATA
# ==============================
try:
    df = pd.read_csv("data/expenses.csv")
except FileNotFoundError:
    st.error("❌ Please run main.py first to generate data.")
    st.stop()

df = preprocess(df)

# ==============================
# SIDEBAR
# ==============================
st.sidebar.title("💰 Expense App")

page = st.sidebar.radio(
    "Navigate",
    [
        "🏠 Dashboard",
        "📊 Financial Overview",
        "📈 Spending Analysis",
        "📍 Location Insights",
        "👤 User Insights",
        "🧠 Smart Recommendations"
    ]
)

# ==============================
# USER INPUT (NEW 🔥)
# ==============================
st.sidebar.markdown("---")
st.sidebar.subheader("➕ Add Expense")

with st.sidebar.form("expense_form"):
    new_amount = st.number_input("Amount", min_value=1)
    new_category = st.selectbox("Category", df['Category'].unique())
    new_city = st.selectbox("City", df['Place'].unique())
    new_type = st.selectbox("Type", ["Need", "Want"])

    submitted = st.form_submit_button("Add Expense")

    if submitted:
        new_row = pd.DataFrame({
            "User_ID": [9999],
            "Date": [pd.Timestamp.today()],
            "Category": [new_category],
            "Amount": [new_amount],
            "Payment_Method": ["UPI"],
            "Place": [new_city],
            "Expense_Type": [new_type]
        })

        df = pd.concat([df, new_row], ignore_index=True)
        df.to_csv("data/expenses.csv", index=False)

        st.sidebar.success("✅ Expense Added Successfully!")

# ==============================
# BUDGET SYSTEM (NEW 🔥)
# ==============================
st.sidebar.markdown("---")
st.sidebar.subheader("💰 Monthly Budget")

budget = st.sidebar.number_input("Set Budget", value=50000)

# ==============================
# FILTERS
# ==============================
st.sidebar.markdown("---")
st.sidebar.subheader("🔍 Filters")

selected_city = st.sidebar.multiselect(
    "Select City",
    df['Place'].unique(),
    default=df['Place'].unique()
)

selected_category = st.sidebar.multiselect(
    "Select Category",
    df['Category'].unique(),
    default=df['Category'].unique()
)

filtered_df = df[
    (df['Place'].isin(selected_city)) &
    (df['Category'].isin(selected_category))
]

if filtered_df.empty:
    st.warning("⚠ No data available for selected filters.")
    st.stop()

# ==============================
# ANALYSIS
# ==============================
category, monthly, place, expense_type, user = analyze(filtered_df)

# ==============================
# 🏠 DASHBOARD
# ==============================
if page == "🏠 Dashboard":

    st.title("💰 Smart Expense Analytics Dashboard")

    col1, col2, col3, col4 = st.columns(4)

    total = filtered_df['Amount'].sum()

    col1.metric("💸 Total Spend", f"₹{total:,.0f}")
    col2.metric("📊 Avg Spend", f"₹{filtered_df['Amount'].mean():,.0f}")
    col3.metric("🔥 Top Category", category.idxmax())
    col4.metric("📍 Top City", place.idxmax())

    # Budget Status
    if total > budget:
        st.error("🚨 Budget Exceeded!")
    else:
        st.success("✅ Within Budget")

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📈 Monthly Trend")
        st.plotly_chart(
            px.line(x=monthly.index.astype(str), y=monthly.values, markers=True),
            use_container_width=True
        )

    with col2:
        st.subheader("🧠 Need vs Want")
        st.plotly_chart(
            px.pie(names=expense_type.index, values=expense_type.values),
            use_container_width=True
        )

# ==============================
# 📊 FINANCIAL OVERVIEW
# ==============================
elif page == "📊 Financial Overview":

    st.title("📊 Financial Overview")

    st.plotly_chart(
        px.bar(x=category.index, y=category.values, color=category.values),
        use_container_width=True
    )

    st.plotly_chart(
        px.line(x=monthly.index.astype(str), y=monthly.values, markers=True),
        use_container_width=True
    )

# ==============================
# 📈 SPENDING ANALYSIS
# ==============================
elif page == "📈 Spending Analysis":

    st.title("📈 Spending Behavior")

    st.info(f"💡 Highest spending in {category.idxmax()}")

    st.plotly_chart(
        px.bar(x=category.index, y=category.values),
        use_container_width=True
    )

# ==============================
# 📍 LOCATION INSIGHTS
# ==============================
elif page == "📍 Location Insights":

    st.title("📍 Location Insights")

    st.warning(f"⚠ Highest spending city: {place.idxmax()}")

    st.plotly_chart(
        px.bar(x=place.index, y=place.values),
        use_container_width=True
    )

# ==============================
# 👤 USER INSIGHTS
# ==============================
elif page == "👤 User Insights":

    st.title("👤 User Behavior")

    col1, col2 = st.columns(2)

    with col1:
        st.plotly_chart(
            px.pie(names=expense_type.index, values=expense_type.values),
            use_container_width=True
        )

    with col2:
        top_users = user.sort_values(ascending=False).head(5)
        st.plotly_chart(
            px.bar(x=top_users.index.astype(str), y=top_users.values),
            use_container_width=True
        )

# ==============================
# 🧠 SMART RECOMMENDATIONS (ADVANCED 🔥)
# ==============================
elif page == "🧠 Smart Recommendations":

    st.title("🧠 Intelligent Financial Advisor")

    score = 0
    total = filtered_df['Amount'].sum()

    # Rules
    if category.max() > 50000:
        st.error(f"⚠ Overspending in {category.idxmax()}")
        score -= 2

    if expense_type['Want'] > expense_type['Need']:
        st.warning("⚠ High WANT spending")
        score -= 2
    else:
        score += 1

    if monthly.iloc[-1] > monthly.mean():
        st.info("📈 Spending increasing")
        score -= 1

    if total > budget:
        st.error("🚨 Budget exceeded")
        score -= 2
    else:
        score += 2

    # Score
    st.markdown("### 🧮 Financial Health Score")

    if score >= 2:
        st.success("🟢 Excellent")
    elif score >= 0:
        st.warning("🟡 Moderate")
    else:
        st.error("🔴 Poor")

    # Suggestions
    st.markdown("### 💡 Suggestions")

    if expense_type['Want'] > expense_type['Need']:
        st.write("✔ Reduce unnecessary spending")

    if total > budget:
        st.write("✔ Control monthly budget")

    if category.idxmax() == "Shopping":
        st.write("✔ Limit shopping expenses")

    if score >= 2:
        st.write("✔ Great financial discipline!")