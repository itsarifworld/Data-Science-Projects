import pandas as pd


# 1. LOAD THE DATA
df = pd.read_csv('online_retail.csv')
print("Shape : ", df.shape)
# (541909, 8)

print("\nFirst 5 rows:")
print(df.head())

print("\nColumn names:", df.columns.tolist())
# ['InvoiceNo', 'StockCode', 'Description', 'Quantity',
#  'InvoiceDate', 'UnitPrice', 'CustomerID', 'Country']


# 2. UNDERSTANDING THE DATA
print("\nData Types")
print(df.dtypes)

print("\nMissing Values")
print(df.isnull().sum())
# CUSTOMER ID HAS 135080 MISSING VALUES


# 3. CLEANING THE DATA
# 3a. Drop rows where customer id is missing
df = df.dropna(subset=["CustomerID"])
print("\nAfter dropping missing CustomerIDs:", df.shape)
# After dropping missing CustomerIDs: (406829, 8)

# 3b. Remove cancelled Order
df = df[~df["InvoiceNo"].astype(str).str.startswith("C")]
print("After removing cancellations:", df.shape)
# After removing cancellations: (397924, 8)

# 3c. Remove rows with zero or negative Quantity / UnitPrice
# Negative quantity = returns (already partly handled above)
# Zero price items are often samples or errors — not real purchases
df = df[df["Quantity"]>0]
df = df[df["UnitPrice"]>0]
print("After removing bad quantities/prices:", df.shape)
# After removing bad quantities/prices: (397884, 8)


# 3d. Fix CustomerID data type
# It's float (135256.0) → convert to integer → string
# We use string so it's treated as an ID, not a number to do math on
df["CustomerID"] = df["CustomerID"].astype(int).astype(str)


# 3e. Create TotalPrice coloumn
# We'll use this for Monetary(M)
df["TotalPrice"] = df["Quantity"]*df["UnitPrice"]
print("\nCleaned data sample:")
print(df[["InvoiceNo", "CustomerID", "InvoiceDate", "Quantity",
          "UnitPrice", "TotalPrice"]].head())


# 4. QUICK SANITY CHECK
print("\n--- Sanity Checks ---")

# How many unique customers do we have?
print("Unique customers:", df["CustomerID"].nunique())
## Unique customers: 4338

# Date range of the data
print("Date range:", df["InvoiceDate"].min(), "→", df["InvoiceDate"].max())
## Date range: 2010-12-01 08:26:00 → 2011-12-09 12:50:00

# Top 5 countries by number of transactions
print("\nTop 5 countries:")
print(df["Country"].value_counts().head())
## Top 5 countries:
## Country
## United Kingdom    354321
## Germany             9040
## France              8341
## EIRE                7236
## Spain               2484


# Total revenue in dataset
print("\nTotal revenue: £{:,.2f}".format(df["TotalPrice"].sum()))
## Total revenue: £8,911,407.90


# 6. SAVE THE CLEANED DATA
df.to_csv("rfm_cleaned.csv", index=False)
print('CLENAED DATA SAVED TO rfm_cleaned.csv')