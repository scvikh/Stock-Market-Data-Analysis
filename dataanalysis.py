
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned dataset
df = pd.read_csv("cleaned_stock_data.csv")

# Convert date
df['Date'] = pd.to_datetime(df['Date'])

# Sort data
df = df.sort_values(['Index', 'Date'])

# Calculate daily percentage returns for each index
df['Daily_Return'] = (
    df.groupby('Index')['Adj Close']
    .pct_change() * 100
)

# Calculate daily price range
df['Daily_Range'] = df['High'] - df['Low']

# Calculate daily price change
df['Price_Change'] = df['Close'] - df['Open']

# Calculate 20-day rolling volatility (annualized)
df['Volatility'] = (
    df.groupby('Index')['Daily_Return']
    .transform(lambda x: x.rolling(20).std() * np.sqrt(252))
)

print(df.head())

plt.figure(figsize=(14, 6))

plt.plot(df['Date'], df['Close'], label='NIFTY 50 Closing Price')

plt.title('NIFTY 50 Historical Price Movement')
plt.xlabel('Date')
plt.ylabel('Closing Price')
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()


plt.figure(figsize=(14, 6))

plt.plot(df['Date'], df['Daily_Return'], linewidth=0.7)

plt.axhline(y=0, linestyle='--')

plt.title('NIFTY 50 Daily Returns')
plt.xlabel('Date')
plt.ylabel('Daily Return (%)')
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()

plt.figure(figsize=(14, 6))

plt.plot(
    df['Date'],
    df['Volatility'] * 100
)

plt.title('NIFTY 50 - 20 Day Rolling Annualized Volatility')
plt.xlabel('Date')
plt.ylabel('Annualized Volatility (%)')
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()

plt.figure(figsize=(14, 6))

plt.plot(df['Date'], df['Daily_Range'], linewidth=0.7)

plt.title('NIFTY 50 Daily High-Low Price Range')
plt.xlabel('Date')
plt.ylabel('Price Range')
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()
