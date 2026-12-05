# 02 - CALCULATE R, F, M VALUES

import pandas as pd

# 1. LOAD CLEANED DATA
df = pd.read_csv('rfm_cleaned.csv', parse_dates=["InvoiceDate"])
print("Loaded Shape : ", df.shape)
print("\n Head : ", df.head())


#2. REFERANCE DATE TODAY
reference_date = df['InvoiceDate'].max() + pd.Timedelta(days=1)
print("\nReference date (our 'today'):", reference_date)


# 3. CALCULATE R, F, M PER CUSTOMER
