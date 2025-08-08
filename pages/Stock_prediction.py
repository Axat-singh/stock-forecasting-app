import streamlit as st 
from pages.utils.model_train_utils import get_data, get_rolling_mean, get_diff_order, get_forecast, scaling, stationarity_check, inverse_scaling, evaluate_model, fit_model
from pages.utils.plotly_figure import plotly_table,moving_avf_forecast
import pandas as pd
import numpy as np


st.set_page_config(
    page_title="Stock Prediction",
    page_icon="chat_with_downward_trend",
    layout="wide")

st.title("Stock Prediction")

col1,col2,col3 = st.columns(3)

with col1:
    ticker = st.text_input('Stock Ticker','AAPL')

rmse = 0

st.subheader(f"Predicting next 30 days Close Price for : {ticker}")

close_price=get_data(ticker)
rolling_price = get_rolling_mean(close_price)
rolling_price.columns = ['Close']


diff_order= get_diff_order(rolling_price)
scaled_data, scaler = scaling(rolling_price)
rmse = evaluate_model(scaled_data,diff_order)

st.write("**Model RMSE Score:**",rmse)

forecast = get_forecast(scaled_data,diff_order)

forecast['Close'] = inverse_scaling(scaler,forecast['Close'])
combined = pd.concat([rolling_price,forecast])
combined.index.name='Date'

st.write("#### Forecast Data (Next 30 days)")
fig_tail = plotly_table(forecast.sort_index(ascending=True).round(3))
fig_tail.update_layout(height= 220)
st.plotly_chart(fig_tail,use_container_width=True)


st.plotly_chart(moving_avf_forecast(combined),use_container_width=True)