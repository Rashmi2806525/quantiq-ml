import pandas as pd
import numpy as np

df = pd.read_csv("features.csv", index_col="Date")
df = df.replace([np.inf, -np.inf], np.nan).dropna()

feats = ["RSI", "Price_vs_MA", "Vol_change"]
X = df[feats].values
y = df["Signal"].values

split = int(len(df) * 0.8)

# Scaling: sabhi features ko same range me laana
mean = X[:split].mean(axis=0)
std = X[:split].std(axis=0)
Xs = (X - mean) / std

Xtr, ytr = Xs[:split], y[:split]

def predict_one(x, k=15):
    dist = np.sqrt(((Xtr - x) ** 2).sum(axis=1))
    nearest = dist.argsort()[:k]
    labels, counts = np.unique(ytr[nearest], return_counts=True)
    return labels[counts.argmax()]

pred = [predict_one(x) for x in Xs]

out = df[["Close", "RSI", "Price_vs_MA", "Vol_change", "Signal"]].copy()
out["Predicted"] = pred
out["Set"] = ["Train"] * split + ["Test"] * (len(df) - split)
out.to_csv("predictions.csv")

test = out[out["Set"] == "Test"]
acc = (test["Signal"] == test["Predicted"]).mean()
base = test["Signal"].value_counts(normalize=True).max()
print("Test accuracy:", round(acc, 3))
print("Baseline (sabse common class):", round(base, 3))