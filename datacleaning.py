import pandas as pd
df = pd.read_csv("indexData.csv")

# 1. Remove duplicate rows
df = df.drop_duplicates()

# 2. Convert numerical columns to numeric
numeric_cols = ['Open', 'High', 'Low', 'Close',
                'Adj Close', 'Volume']

df[numeric_cols] = df[numeric_cols].apply(
    pd.to_numeric, errors='coerce'
)

# 3. Remove rows with missing values
df = df.dropna(subset=['Index', 'Date'] + numeric_cols)

# 4. Remove rows containing negative values
df = df[(df[numeric_cols] >= 0).all(axis=1)]

# 5. Keep only Indian stock market indices
indian_indices = [
    'NSEI'
]

df = df[df['Index'].str.upper().isin(indian_indices)]

# 6. Convert Date column to datetime
df['Date'] = pd.to_datetime(df['Date'], errors='coerce')

# Remove invalid dates
df = df.dropna(subset=['Date'])

# 7. Reset index
df = df.reset_index(drop=True)

# Save cleaned dataset
df.to_csv("cleaned_stock_data.csv", index=False)

print("Data cleaning completed!")
print("Remaining rows:", len(df))
print(df.isnull().sum())
print(df.head())
