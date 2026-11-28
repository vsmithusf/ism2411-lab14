### Self-Assessment Questions ###
#1# drop feels the most ambiguous to me because its usage depends on whether the missing values are crucial to the dataset or not.
### If the dataset is missing values in columns that are integral to the dataset, then it would be appropriate to remove those rows.
#2# I believe that my reasoning for each cleaning decision can explain well to someone that doesn't know the dataset why I made those
### decisions while cleaning my dataset.
#3# Running describe() for the first time, I did not know that Pandas kept track of quartile percentages and mean, max, and min values
### in the background while I cleaned and worked with my dataset.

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
df = df.dropna(subset=["order_id", "order_date"])
# Reason: rows cannot be missing these essential identifiers
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean())
# Reason: missing values not crucial, filling with mean is acceptable
print("New shape:", df.shape)
df.isnull().sum()
df.info()

print(" ")
print("----- Exercise 4: Fix Types -----")
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
print(f"NaT dates: {df["order_date"].isnull().sum()}")
df["unit_price"] = df["unit_price"].str.replace("$", "", regex=False).str.replace(",", "", regex=False).astype(float)
df["quantity_sold"] = df["quantity_sold"].astype(int)
df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)
print(df.dtypes)

print(" ")
print("----- Exercise 5: Check Duplicates -----")
print(f"Duplicate rows: {df.duplicated().sum()}")
df = df.drop_duplicates()
print("New shape:", df.shape)

print(" ")
print("----- Exercise 6 -----")
print(df.describe())

#1# The maximum value of the quantity_sold column is suspiciously high and unrealistic compared to the other data points. This leads me 
### to believe that this value of 9999.0 may be a placeholder value and not a realistic data point in the dataset.
#2# The minimum of the unit_price column is a large negative number, which should not be possible. This may have happened because the data
### was incorrectly inputted, possibly through incorrect calculations.
df = df[df["quantity_sold"] != 9999]
# Reason: a quantity_sold value of 9999 is likely a placeholder and not a real data point, so it should not be included

print(" ")
print("----- Exercise 7 -----")
df.to_csv("data/clean_sales.csv", index=False)
print("\nSaved clean_sales.csv")

