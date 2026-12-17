import pandas as pd

df = pd.read_csv("stock_data.csv", index_col="Date")

# Feature 1: Moving Average (10 din)
df["MA10"] = df["Close"].rolling(10).mean()
df["Price_vs_MA"] = df["Close"] / df["MA10"]

# Feature 2: RSI (14 din)
change = df["Close"].diff()
gain = change.clip(lower=0).rolling(14).mean()
loss = (-change.clip(upper=0)).rolling(14).mean()
df["RSI"] = 100 - (100 / (1 + gain / loss))

# Feature 3: Volume change
df["Vol_change"] = df["Volume"].pct_change()

# Target: agle 5 din ka return
df["Future_return"] = df["Close"].shift(-5) / df["Close"] - 1

def label(r):
    if r > 0.01:
        return "Buy"
    elif r < -0.01:
        return "Sell"
    return "Hold"

df["Signal"] = df["Future_return"].apply(label)

df = df.dropna()
df.to_csv("features.csv")

print(df[["Close", "RSI", "Price_vs_MA", "Vol_change", "Signal"]].tail())
print(df["Signal"].value_counts())