print(" ")
print("----- Exercise 1: Inspect -----")
import pandas as pd
df = pd.read_csv("data/messy_sales.csv")
df.isnull().sum()
df.info()

#1# The unit price column should be a 'float' type, but is instead a 'string' type
#2# The order ID column is missing 31 entries of data, shown by df.info()
#3# Similarly, the order date column is missing 25 entires of data

print(" ")
print("----- Exercise 2: Standardize Column Names -----")
df.columns = df.columns.str.lower().str.replace(" ", "_")
print(df.columns)

print(" ")
print("----- Exercise 3: Handle Missing Values -----")
print("Raw shape:", df.shape)
df = df.dropna(subset=["order_id", "order_date", "region", "customer_id"])
# Reason: rows cannot be missing these essential identifiers
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean())
# Reason: missing values not crucial, filling with mean is acceptable
print("New shape:", df.shape)
df.isnull().sum()
df.info()

print(" ")
print("----- Exercise 4 -----")



print(" ")
print("----- Exercise 5 -----")



print(" ")
print("----- Exercise 6 -----")



print(" ")
print("----- Exercise 7 -----")


