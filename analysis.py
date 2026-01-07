import pandas as pd
import matplotlib.pyplot as plt
import os

# Ensure output directory exists
os.makedirs("output", exist_ok=True)

# Load data
df = pd.read_csv("data/expenses.csv")
df["date"] = pd.to_datetime(df["date"])

# Categorization function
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

# Expenses only
expense_df = df[df["amount"] < 0]
category_spending = (
    expense_df.groupby("category")["amount"]
    .sum()
    .abs()
    .sort_values(ascending=False)
)

# --- Bar Chart ---
plt.figure()
category_spending.plot(kind="bar")
plt.title("Spending by Category")
plt.ylabel("Amount")
plt.xlabel("Category")
plt.tight_layout()
plt.savefig("output/spending_by_category_bar.png")
plt.close()

# --- Pie Chart ---
plt.figure()
category_spending.plot(kind="pie", autopct="%1.1f%%")
plt.title("Expense Distribution")
plt.ylabel("")
plt.tight_layout()
plt.savefig("output/expense_distribution_pie.png")
plt.close()

print("Charts saved successfully in the output/ folder.")
