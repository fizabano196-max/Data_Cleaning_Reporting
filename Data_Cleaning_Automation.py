import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Sample Dataset
data = {
    "Customer_ID": [101,102,103,104,105,105,106,107,108,109],
    "Name": ["Amit","Riya","Karan","Neha","Pooja","Pooja","Rahul","Sneha","Arjun","Simran"],
    "Age": [25,30,np.nan,28,35,35,40,np.nan,29,31],
    "City": ["Jaipur","Delhi","Delhi","Mumbai","Jaipur","Jaipur","Pune","Delhi",None,"Mumbai"],
    "Sales": [5000,7000,6500,np.nan,8000,8000,9000,7200,6800,7500]
}

df = pd.DataFrame(data)

print("Original Dataset")
print(df)

# Missing Values
df["Age"].fillna(df["Age"].mean(), inplace=True)
df["Sales"].fillna(df["Sales"].mean(), inplace=True)
df["City"].fillna("Unknown", inplace=True)

# Remove Duplicate Records
df = df.drop_duplicates()

print("\nCleaned Dataset")
print(df)

# Save Cleaned Data
df.to_csv("Cleaned_Data.csv", index=False)

# Summary Report
print("\nSummary Report")
print(df.describe())

# Sales Chart
plt.figure(figsize=(8,5))
plt.bar(df["Customer_ID"].astype(str), df["Sales"])
plt.title("Customer Sales Report")
plt.xlabel("Customer ID")
plt.ylabel("Sales")
plt.show()