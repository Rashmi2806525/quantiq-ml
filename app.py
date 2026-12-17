import streamlit as st
import pandas as pd

st.title("QuantIQ: Reliance Buy/Sell/Hold Signals")

df = pd.read_csv("predictions.csv", index_col="Date")
test = df[df["Set"] == "Test"]

acc = (test["Signal"] == test["Predicted"]).mean()
base = test["Signal"].value_counts(normalize=True).max()

c1, c2 = st.columns(2)
c1.metric("Test accuracy", f"{acc:.1%}")
c2.metric("Baseline", f"{base:.1%}")
st.caption("Honest note: model baseline ke barabar hai, yaani sirf technical indicators se short-term prediction mushkil hai.")

st.subheader("Price chart")
st.line_chart(df["Close"])

st.subheader("Latest predictions")
st.dataframe(test[["Close", "RSI", "Signal", "Predicted"]].tail(20))

st.subheader("Predicted signal count (Test)")
st.bar_chart(test["Predicted"].value_counts())