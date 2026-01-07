import streamlit as st
import pandas as pd
from PIL import Image

st.set_page_config(page_title="Smart Expense Analyzer", layout="centered")

st.title("💸 Smart Expense Analyzer")
st.write("Analyze your expenses, categories, and spending patterns.")

# Load data
df = pd.read_csv("data/expenses.csv")
df["date"] = pd.to_datetime(df["date"])

# Categorization logic
def categorize(description):
    desc = description.lower()

    if "swiggy" in desc or "zomato" in desc or "food" in desc or "starbucks" in desc:
        return "Food"
    elif "uber" in desc or "ola" in desc or "ride" in desc:
        return "Transport"
    elif "netflix" in desc or "subscription" in desc:
        return "Entertainment"
    elif "electricity" in desc or "bill" in desc:
        return "Utilities"
    elif "amazon" in desc or "shopping" in desc or "groceries" in desc:
        return "Shopping"
    elif "salary" in desc:
        return "Income"
    elif "recharge" in desc or "mobile" in desc:
        return "Mobile"
    else:
        return "Other"

df["category"] = df["description"].apply(categorize)

# KPIs
total_income = df[df["amount"] > 0]["amount"].sum()
total_expense = abs(df[df["amount"] < 0]["amount"].sum())
net_balance = total_income - total_expense

st.subheader("📌 Key Metrics")
col1, col2, col3 = st.columns(3)
col1.metric("Total Income", f"₹{total_income:,.0f}")
col2.metric("Total Expenses", f"₹{total_expense:,.0f}")
col3.metric("Net Balance", f"₹{net_balance:,.0f}")

st.divider()

# Show charts
st.subheader("📊 Expense Visualizations")

bar_img = Image.open("output/spending_by_category_bar.png")
pie_img = Image.open("output/expense_distribution_pie.png")

st.image(bar_img, caption="Spending by Category", use_column_width=True)
st.image(pie_img, caption="Expense Distribution", use_column_width=True)

st.divider()

# Show raw data
with st.expander("📄 View Raw Expense Data"):
    st.dataframe(df)
