import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# Load Dataset
# -----------------------------
df = pd.read_csv("retail_sales.csv")

print("\nFirst Five Rows")
print(df.head())

print("\nDataset Information")
print(df.info())

print("\nMissing Values")
print(df.isnull().sum())

# -----------------------------
# Remove Missing Values
# -----------------------------
df = df.dropna()

# -----------------------------
# Basic Statistics
# -----------------------------
print("\nSummary Statistics")
print(df.describe())

# -----------------------------
# Total Sales
# -----------------------------
total_sales = df["Sales"].sum()
print("\nTotal Sales:", total_sales)

# -----------------------------
# Average Sales
# -----------------------------
average_sales = df["Sales"].mean()
print("Average Sales:", average_sales)

# -----------------------------
# Sales by Category
# -----------------------------
category_sales = df.groupby("Category")["Sales"].sum()

print("\nSales by Category")
print(category_sales)

# -----------------------------
# Best Selling Category
# -----------------------------
best_category = category_sales.idxmax()

print("\nBest Selling Category:", best_category)

# -----------------------------
# Sales Visualization
# -----------------------------
plt.figure(figsize=(8,5))
category_sales.plot(kind="bar")
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")
plt.tight_layout()
plt.show()

# -----------------------------
# Monthly Sales
# -----------------------------
df["Date"] = pd.to_datetime(df["Date"])

df["Month"] = df["Date"].dt.month_name()

monthly_sales = df.groupby("Month")["Sales"].sum()

plt.figure(figsize=(10,5))
monthly_sales.plot(kind="line", marker="o")
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.grid(True)
plt.tight_layout()
plt.show()

# -----------------------------
# Conclusion
# -----------------------------
print("\nPROJECT COMPLETED SUCCESSFULLY")