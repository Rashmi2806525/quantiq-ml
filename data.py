import yfinance as yf

df = yf.download("RELIANCE.NS", start="2020-01-01", end="2026-12-01")
df.columns = df.columns.get_level_values(0)
df.to_csv("stock_data.csv")

print(df.head())
print("Total rows:", len(df))