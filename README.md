\# QuantIQ: Buy/Sell/Hold Signal Dashboard

**Live demo:** https://quantiq-ml-dhjhfrsmownqtb4ekk8gnf.streamlit.app/



Reliance Industries (NSE) ke stock data se Buy/Sell/Hold signal predict karne wala ML project.



\## Kya kiya

1\. yfinance se 2020-2026 ka daily data download kiya

2\. Features banaye: RSI, 10-day moving average ratio, volume change

3\. Target: agle 5 din me return > +1% = Buy, < -1% = Sell, beech me = Hold

4\. Time-based split: pehle 80% train, aakhri 20% test (future leak nahi hota)

5\. KNN model numpy se khud implement kiya (scikit-learn laptop pe blocked tha)

6\. Streamlit dashboard banaya



\## Result

\- Test accuracy: 35.5%

\- Baseline (sabse common class): 35.8%

\- Scikit-learn RandomForest bhi try kiya (Colab me): \~36-37%



\## Seekha kya

Sirf technical indicators se short-term price predict karna bahut mushkil hai. Model baseline ke barabar raha, aur main isse chhupa nahi rahi. Isse maine baseline compare karna, time-based split, aur classification report padhna seekha.



\## Aage kya

\- Zyada stocks ka data

\- News sentiment features

\- Alag time horizon try karna



\## Run kaise kare

pip install yfinance pandas numpy streamlit

python data.py

python features.py

python predictions.py

python -m streamlit run app.py



!\[Dashboard](dashboard.png)

