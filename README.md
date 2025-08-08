# 📈 Stock Analysis & Forecasting Web App

This project is a **Streamlit-based dashboard** that allows users to **analyze stocks** in real-time and **forecast future stock prices** using ARIMA-based time series modeling.

Users can interactively explore:
- Company fundamentals
- Daily historical trends
- Visual technical indicators (RSI, MACD, Moving Averages)
- 30-day forecasted prices

---

## 🚀 Features

### 🧐 Stock Analysis
- Real-time data from Yahoo Finance
- Key financial metrics and ratios
- Last 10 days’ historical table
- Interactive charts: Line & Candlestick
- Technical Indicators: RSI, MACD, SMA

### 🔮 Stock Forecasting
- Stationarity check and differencing
- Scaled data preprocessing
- ARIMA model with optimized differencing order
- Rolling average and 30-day prediction
- RMSE evaluation metric

---

## 🗂️ Project Folder Structure

Time Series Project/
│
├── Trading_App.py # Streamlit app entry point
├── README.md
├── requirements.txt
│
├── pages/
│ ├── Stock_analysis.py # For company data & charts
│ ├── Stock_prediction.py # For forecasting logic
│ └── utils/
│ ├── plotly_figure.py # Visualization components
│ ├── model_train_utils.py # ARIMA modeling functions
│ ├── sources.txt
│ └── init.py

---

## To Run
```bash
pip install -r requirements.txt
streamlit run Trading_App.py
