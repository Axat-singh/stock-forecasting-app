import plotly.graph_objects as go
import dateutil
import datetime

import plotly.graph_objects as go

import plotly.graph_objects as go

import plotly.graph_objects as go

import plotly.graph_objects as go

def plotly_table(df):
    rowOddColor = '#e1efff'
    rowEvenColor = 'white'
    headerColor = '#0078ff'

    # Convert MultiIndex columns to string
    df.columns = [' '.join(str(level) for level in col).strip() if isinstance(col, tuple) else str(col) for col in df.columns]

    # Reset index to include it in the table
    df_reset = df.reset_index()

    fig = go.Figure(data=[go.Table(
        header=dict(
            values=["<b>" + str(col) + "</b>" for col in df_reset.columns],
            fill_color=headerColor,
            line_color='white',
            align='center',
            font=dict(color='white', size=15),
            height=35
        ),
        cells=dict(
            values=[df_reset[col].astype(str).tolist() for col in df_reset.columns],
            fill_color=[[rowOddColor, rowEvenColor] * (len(df_reset) // 2 + 1)],
            align='center',
            line_color='white',
            font=dict(color='black', size=15)
        )
    )])

    fig.update_layout(height=400, margin=dict(l=0, r=0, t=0, b=0))
    return fig

# def moving_avf_forecast(forecast):
#     fig=go.Figure()

#     fig.add_trace(go.Scatter(x=forecast.index[:-30],y=forecast['Close'].iloc[:-30],
#                              mode='lines',
#                              name='Close Price', line = dict(width = 2,color = 'black')))
#     fig.add_trace(go.Scatter(x=forecast.index[-31:],y=forecast['Close'].iloc[-31:],
#                              mode='lines',
#                              name='Future Close Price', line = dict(width = 2,color = 'red')))
#     fig.update_xaxes(rangeslider_visible=True),
#     fig.update_layout(height = 500, margin = dict(l=0,r=20,t=20,b=0), plot_bgcolor = 'white',paper_bgcolor = '#e1efff',legend=dict(yanchor="top",xanchor="right"))   

#     return fig
def moving_avf_forecast(forecast):
    fig = go.Figure()

    historical = forecast.iloc[:-30]
    future = forecast.iloc[-30:]

    fig.add_trace(go.Scatter(
        x=historical.index,
        y=historical['Close'],
        mode='lines',
        name='Historical Close Price',
        line=dict(width=2, color='black')
    ))

    fig.add_trace(go.Scatter(
        x=future.index,
        y=future['Close'],
        mode='lines',
        name='Forecasted Close Price',
        line=dict(width=2, color='red', dash='dash')
    ))

    fig.update_xaxes(
        showline=True,
        linewidth=1,
        linecolor='black',
        tickfont=dict(size=12, color='black'),
        gridcolor='lightgray',
        rangeslider_visible=True
    )

    fig.update_yaxes(
        showline=True,
        linewidth=1,
        linecolor='black',
        tickfont=dict(size=12, color='black'),
        gridcolor='lightgray'
    )

    fig.update_layout(
        height=500,
        margin=dict(l=0, r=20, t=20, b=0),
        plot_bgcolor='white',
        paper_bgcolor='white',
        legend=dict(
            orientation="h",
            yanchor="top",
            y=1.02,
            xanchor="center",
            x=1,
            font=dict(size=12, color="black"),
            bgcolor="rgba(255, 255, 255, 0.8)",
            bordercolor="lightgray",
            borderwidth=1
        )
    )

    return fig



def filter_data(dataframe,num_period):
    if num_period == '5d':
        date = dataframe.index[-1] + dateutil.relativedelta.relativedelta(days=-5)
    elif num_period == '1mo':
        date = dataframe.index[-1] + dateutil.relativedelta.relativedelta(months=-1)
    elif num_period == '6mo':
        date = dataframe.index[-1] + dateutil.relativedelta.relativedelta(months=-6)
    elif num_period == '1y':
        date = dataframe.index[-1] + dateutil.relativedelta.relativedelta(years=-1)
    elif num_period == '5y':
        date = dataframe.index[-1] + dateutil.relativedelta.relativedelta(years=-5)
    elif num_period == 'ytd':
        date = datetime.datetime(dataframe.index[-1].year,1,1).strftime('%Y-%m-%d')
    else:
        date = dataframe.index[0]
    return dataframe.reset_index()[dataframe.reset_index()['Date']>date]


def close_chart(dataframe, num_period=False):
    if num_period:
        dataframe = filter_data(dataframe, num_period)
    
    fig = go.Figure()

    fig.add_trace(go.Scatter(x=dataframe['Date'], y=dataframe['Open'],
                             mode='lines', name='Open',
                             line=dict(width=2, color='#5ab7ff')))
    
    fig.add_trace(go.Scatter(x=dataframe['Date'], y=dataframe['Close'],
                             mode='lines', name='Close',
                             line=dict(width=2, color='black')))
    
    fig.add_trace(go.Scatter(x=dataframe['Date'], y=dataframe['High'],
                             mode='lines', name='High',
                             line=dict(width=2, color='#0078ff')))
    
    fig.add_trace(go.Scatter(x=dataframe['Date'], y=dataframe['Low'],
                             mode='lines', name='Low',
                             line=dict(width=2, color='red')))

    fig.update_xaxes(
        showline=True,
        linewidth=1,
        linecolor='black',
        tickfont=dict(size=12, color='black'),
        gridcolor='lightgray',
        rangeslider_visible=True
    )

    fig.update_yaxes(
        showline=True,
        linewidth=1,
        linecolor='black',
        tickfont=dict(size=12, color='black'),
        gridcolor='lightgray'
    )

    fig.update_layout(
        height=500,
        margin=dict(l=0, r=20, t=20, b=0),
        plot_bgcolor='white',
        paper_bgcolor='#e1efff',
        font=dict(color='black'),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="center",
            x=0.5,
            font=dict(size=12, color="black"),
            bgcolor="rgba(255, 255, 255, 0.8)",
            bordercolor="lightgray",
            borderwidth=1
        )
    )

    return fig


# def candlestick(dataframe,num_period):
#     dataframe = filter_data(dataframe,num_period)
#     fig = go.Figure()
#     fig.add_trace(go.Candlestick(x=dataframe['Date'],open=dataframe['Open'], high=dataframe['High'],low=dataframe['Low'], close=dataframe['Close']))

#     fig.update_layout(showlegend=False,height=500,margin=dict(l=0,r=20,t=20,b=0), plot_bgcolor='white',paper_bgcolor='#e1efff')
#     return fig
def candlestick(dataframe, num_period):
    dataframe = filter_data(dataframe, num_period)

    fig = go.Figure()
    fig.add_trace(go.Candlestick(
        x=dataframe['Date'],
        open=dataframe['Open'],
        high=dataframe['High'],
        low=dataframe['Low'],
        close=dataframe['Close'],
        name='Candlestick'
    ))

    fig.update_xaxes(
        showline=True,
        linewidth=1,
        linecolor='black',
        tickfont=dict(size=12, color='black'),
        gridcolor='lightgray',
        rangeslider_visible=True
    )

    fig.update_yaxes(
        showline=True,
        linewidth=1,
        linecolor='black',
        tickfont=dict(size=12, color='black'),
        gridcolor='lightgray'
    )

    fig.update_layout(
        showlegend=False,  # set True if you add overlays later
        height=500,
        margin=dict(l=0, r=20, t=20, b=0),
        plot_bgcolor='white',
        paper_bgcolor='#e1efff',
        font=dict(color='black')
    )

    return fig


def RSI(dataframe, num_period):
    # Step 1: Use a standard RSI period (usually 14 days)
    rsi_period = 14

    # Step 2: Calculate price difference
    delta = dataframe['Close'].diff()

    # Step 3: Separate gains and losses
    gain = delta.where(delta > 0, 0.0)
    loss = -delta.where(delta < 0, 0.0)

    # Step 4: Calculate average gain and loss
    avg_gain = gain.rolling(window=rsi_period, min_periods=rsi_period).mean()
    avg_loss = loss.rolling(window=rsi_period, min_periods=rsi_period).mean()

    # Step 5: Compute RSI
    rs = avg_gain / avg_loss
    rsi = 100 - (100 / (1 + rs))

    # Step 6: Attach RSI to dataframe
    dataframe['RSI'] = rsi

    # Step 7: Filter the dataframe using string-based period like '1y'
    dataframe = filter_data(dataframe, num_period)

    # Step 8: Plot RSI
    fig = go.Figure()

    # RSI line
    fig.add_trace(go.Scatter(
        x=dataframe['Date'], y=dataframe['RSI'],
        name='RSI',
        line=dict(width=2, color='orange')
    ))

    # Overbought (70) line
    fig.add_trace(go.Scatter(
        x=dataframe['Date'], y=[70] * len(dataframe),
        name='Overbought (70)',
        line=dict(width=2, color='red', dash='dash')
    ))

    # Oversold (30) line
    fig.add_trace(go.Scatter(
        x=dataframe['Date'], y=[30] * len(dataframe),
        name='Oversold (30)',
        line=dict(width=2, color='green', dash='dash')
    ))

    # Highlight oversold zone (green band between 30-70)
    fig.add_shape(
        type='rect',
        xref='paper', yref='y',
        x0=0, x1=1, y0=30, y1=70,
        fillcolor='#b6e5c3', opacity=0.2,
        layer='below', line_width=0
    )

    # Layout
    fig.update_layout(
    yaxis_range=[0, 100],
    height=250,
    margin=dict(l=0, r=0, t=0, b=0),
    plot_bgcolor='white',
    paper_bgcolor='white',
    legend=dict(
        orientation="h",
        yanchor="top",
        y=1.02,
        xanchor="right",
        x=1,
        font=dict(
            size=12,
            color="black"  
        ),
        bgcolor="rgba(255, 255, 255, 0.8)",  
        bordercolor="lightgray",
        borderwidth=1
    )
)
    fig.update_xaxes(
    showline=True,
    linewidth=1,
    linecolor='black',
    tickfont=dict(size=12, color='black'),
    gridcolor='lightgray'
)

    fig.update_yaxes(
    showline=True,
    linewidth=1,
    linecolor='black',
    tickfont=dict(size=12, color='black'),
    gridcolor='lightgray'
)

    return fig



def Moving_average(dataframe, num_period):
    # Calculate 50-day Simple Moving Average using pandas
    dataframe['SMA_50'] = dataframe['Close'].rolling(window=50).mean()

    # Optional: Filter last 'num_period' rows
    dataframe = filter_data(dataframe, num_period)

    # Plot
    fig = go.Figure()

    fig.add_trace(go.Scatter(x=dataframe['Date'], y=dataframe['Open'],
                             mode='lines', name='Open',
                             line=dict(width=2, color='#5ab7ff')))
    
    fig.add_trace(go.Scatter(x=dataframe['Date'], y=dataframe['Close'],
                             mode='lines', name='Close',
                             line=dict(width=2, color='black')))
    
    fig.add_trace(go.Scatter(x=dataframe['Date'], y=dataframe['High'],
                             mode='lines', name='High',
                             line=dict(width=2, color='#0078ff')))
    
    fig.add_trace(go.Scatter(x=dataframe['Date'], y=dataframe['Low'],
                             mode='lines', name='Low',
                             line=dict(width=2, color='red')))
    
    fig.add_trace(go.Scatter(x=dataframe['Date'], y=dataframe['SMA_50'],
                             mode='lines', name='SMA 50',
                             line=dict(width=2, color='purple')))

    # Axis formatting
    fig.update_xaxes(
        rangeslider_visible=True,
        showline=True, linewidth=1, linecolor='black',
        tickfont=dict(size=12, color='black'),
        gridcolor='lightgray'
    )

    fig.update_yaxes(
        showline=True, linewidth=1, linecolor='black',
        tickfont=dict(size=12, color='black'),
        gridcolor='lightgray'
    )

    # Layout and legend
    fig.update_layout(
        height=500,
        margin=dict(l=0, r=20, t=20, b=0),
        plot_bgcolor='white',
        paper_bgcolor='#e1efff',
        font=dict(color='black'),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.05,
            xanchor="center",
            x=0.5,
            font=dict(size=12, color="black"),
            bgcolor="rgba(255,255,255,0.8)",
            bordercolor="lightgray",
            borderwidth=1
        )
    )

    return fig


def MACD(dataframe, num_period):
    # Calculate EMAs
    exp1 = dataframe['Close'].ewm(span=12, adjust=False).mean()
    exp2 = dataframe['Close'].ewm(span=26, adjust=False).mean()

    # MACD line and Signal line
    dataframe['MACD'] = exp1 - exp2
    dataframe['MACD Signal'] = dataframe['MACD'].ewm(span=9, adjust=False).mean()
    dataframe['MACD Hist'] = dataframe['MACD'] - dataframe['MACD Signal']

    # Filter last 'num_period' rows
    dataframe = filter_data(dataframe, num_period)

    # Color for histogram bars (positive = green, negative = red)
    colors = ['green' if val >= 0 else 'red' for val in dataframe['MACD Hist']]

    # Plot
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=dataframe['Date'], y=dataframe['MACD'],
        name='MACD', line=dict(width=2, color='orange')
    ))

    fig.add_trace(go.Scatter(
        x=dataframe['Date'], y=dataframe['MACD Signal'],
        name='Signal', line=dict(width=2, color='red', dash='dash')
    ))

    fig.add_trace(go.Bar(
        x=dataframe['Date'], y=dataframe['MACD Hist'],
        name='Histogram', marker_color=colors, opacity=0.5
    ))

    # Axis formatting
    fig.update_xaxes(
        showline=True, linewidth=1, linecolor='black',
        tickfont=dict(size=12, color='black'),
        gridcolor='lightgray'
    )
    fig.update_yaxes(
        showline=True, linewidth=1, linecolor='black',
        tickfont=dict(size=12, color='black'),
        gridcolor='lightgray'
    )

    # Layout and legend
    fig.update_layout(
        height=250,
        margin=dict(l=0, r=0, t=0, b=0),
        plot_bgcolor='white',
        paper_bgcolor='#e1efff',
        font=dict(color='black'),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.05,
            xanchor="center",
            x=0.5,
            font=dict(size=12, color="black"),
            bgcolor="rgba(255,255,255,0.8)",
            bordercolor="lightgray",
            borderwidth=1
        )
    )

    return fig