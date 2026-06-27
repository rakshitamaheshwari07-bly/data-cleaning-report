import pandas as pd

df = pd.read_csv('raw_sales_data.csv')
print(df.shape)
print(df.isna().sum())        # missing values per column
print(df.duplicated().sum())  # how many duplicate rows
print(df.dtypes)

 # remove duplicates 
df = df.drop_duplicates()

 # standarlize text columns 
df['Region'] = df['Region'].str.strip().str.title()
df['Product'] = df['Product'].str.strip().str.title()

 # fixing the mixed date formats 
 
df['OrderDate'] = pd.to_datetime(df['OrderDate'], format='mixed', dayfirst=False, errors='coerce')

 # handles missing values 

# Customer missing -> can't guess, drop those rows or mark 'Unknown'
df['Customer'] = df['Customer'].fillna('Unknown')

# Region/Product missing -> mark as 'Unknown' too (categorical)
df['Region'] = df['Region'].fillna('Unknown')
df['Product'] = df['Product'].fillna('Unknown')

# Quantity missing -> fill with median (numeric, skewed-safe)
df['Quantity'] = df['Quantity'].fillna(df['Quantity'].median())

# Price missing -> fill with median price per Product
df['Price'] = df.groupby('Product')['Price'].transform(lambda x: x.fillna(x.median()))

# Recalculate Amount wherever it's missing or wrong
df['Amount'] = df['Quantity'] * df['Price']

# final sanity check

print(df.isna().sum())       # should be all 0 now
print(df.duplicated().sum()) # should be 0
df.to_csv('clean_sales_data.csv', index=False)

 # automated reporting 
 
import matplotlib.pyplot as plt

summary = df.groupby('Region')['Amount'].sum().sort_values(ascending=False)
print(summary)

summary.plot(kind='bar', title='Total Sales by Region')
plt.ylabel('Amount')
plt.tight_layout()
plt.savefig('sales_by_region.png')