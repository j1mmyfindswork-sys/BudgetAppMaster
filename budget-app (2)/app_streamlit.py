import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from io import BytesIO
import base64

st.set_page_config(page_title="Budget & Grocery Planner", page_icon="💰")

# Inject PWA manifest
st.markdown(
    """
    <link rel="manifest" href="/static/manifest.json">
    <link rel="apple-touch-icon" sizes="512x512" href="/static/icon.png">
    <meta name="theme-color" content="#16a34a">
    """, unsafe_allow_html=True
)

st.title("💰 Budget & Grocery Planner")

# Sidebar inputs
income = st.sidebar.number_input("Monthly Income ($)", value=4100)
rent = st.sidebar.number_input("Rent ($)", value=1900)
car_payment = st.sidebar.number_input("Car Payment ($)", value=700)
utilities = st.sidebar.number_input("Utilities ($)", value=30)
insurance = st.sidebar.number_input("Insurance ($)", value=160)
gym = st.sidebar.number_input("Gym Membership ($)", value=15)
food = st.sidebar.number_input("Food & Snacks ($)", value=500)

expenses = {
    "Rent": rent,
    "Car Payment": car_payment,
    "Utilities": utilities,
    "Insurance": insurance,
    "Gym": gym,
    "Food & Snacks": food
}

# DataFrame of expenses
df = pd.DataFrame(list(expenses.items()), columns=["Category", "Amount ($)"])
df.loc[len(df)] = ["Total Expenses", df["Amount ($)"].sum()]
df.loc[len(df)] = ["Remaining (Savings)", income - df["Amount ($)"].sum()]

st.subheader("Budget Breakdown")
st.table(df)

# Pie chart
fig, ax = plt.subplots()
expense_only = df.iloc[:-2]  # exclude last two summary rows
ax.pie(expense_only["Amount ($)"], labels=expense_only["Category"], autopct='%1.1f%%')
ax.set_title("Expense Distribution")
st.pyplot(fig)

# Grocery planning
st.subheader("Grocery List (per paycheck)")
grocery_items = {
    "Chicken (2lb)": 8,
    "Steak (2lb)": 14,
    "Rice (5lb bag)": 3,
    "Mushrooms": 2,
    "Broccoli": 3,
    "Assorted Cheese Tray": 4,
    "Charcuterie Meats": 6,
    "Olives": 3,
    "Protein Shakes (pack)": 12,
    "Protein Bars (box)": 10
}

grocery_df = pd.DataFrame(list(grocery_items.items()), columns=["Item", "Price ($)"])
grocery_df.loc[len(grocery_df)] = ["Total", grocery_df["Price ($)"].sum()]
st.table(grocery_df)

# Export Excel
if st.button("Export Budget + Groceries to Excel"):
    with pd.ExcelWriter("budget.xlsx", engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="Budget")
        grocery_df.to_excel(writer, index=False, sheet_name="Groceries")
    with open("budget.xlsx", "rb") as f:
        b64 = base64.b64encode(f.read()).decode()
        href = f'<a href="data:application/octet-stream;base64,{b64}" download="budget.xlsx">📥 Download Excel</a>'
        st.markdown(href, unsafe_allow_html=True)
