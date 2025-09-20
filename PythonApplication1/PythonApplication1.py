import pandas as pd
import numpy as np

# ----- TASK 1 EXERCISE -----
# Load customer data
customers = pd.read_csv("customers.csv")

# Calculate average per order
customers["Avg_Per_Order"] = customers["Total_Spent"] / customers["Orders"]

# Classify customers into tiers
def classify_tier(avg):
    if avg < 250:
        return "Low"
    elif avg < 300:
        return "Medium"
    else:
        return "High"

customers["Customer_Tier"] = customers["Avg_Per_Order"].apply(classify_tier)

print("=== Customer Analysis ===")
print(customers[["Customer_ID", "Name", "Orders", "Total_Spent", "Avg_Per_Order", "Customer_Tier"]])

# Top 3 Customers
top3 = customers.sort_values(by="Total_Spent", ascending=False).head(3)
print("\n=== Top 3 Customers ===")
print(top3[["Name", "Total_Spent", "Customer_Tier"]])
print("\n--------------------------------------------------------------------------------------------------")

# ----- TASK 2 EXERCISE -----
# Load employee data
employees = pd.read_csv("employees.csv")

# === 1. Average Salary per Department ===
dept_avg = employees.groupby("Department")["Salary"].mean().reset_index()

print("=== Average Salary per Department ===")
print(dept_avg)

# === 2. Salary Distribution ===
salaries = employees["Salary"].values
mean = np.mean(salaries)
std = np.std(salaries)
max_salary = np.max(salaries)
min_salary = np.min(salaries)

print("\n=== Salary Distribution ===")
print(f"Mean: {mean:.1f}")
print(f"Std Dev: {std:.12f}")
print(f"Max: {max_salary}")
print(f"Min: {min_salary}")

# === 3. Top 3 Highest-Paid Employees ===
top3 = employees.sort_values(by="Salary", ascending=False).head(3)

print("\n=== Top 3 Highest-Paid Employees ===")
print(top3[["Name", "Department", "Salary"]])