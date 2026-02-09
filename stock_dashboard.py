#!/usr/bin/env python
# coding: utf-8

# In[6]:


# Stock Market Dashboard - Portfolio Project
# By: Chandru

# Import libraries
import yfinance as yf
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime, timedelta

print("📊 STOCK MARKET DASHBOARD")
print("=" * 50)

# Step 1: Get stock data
def get_stock_data(ticker, period="1y"):
    """
    Fetch stock data from Yahoo Finance
    ticker: Stock symbol (e.g., 'RELIANCE.NS' for Indian stocks)
    period: Time period (1mo, 3mo, 6mo, 1y, 2y)
    """
    print(f"Fetching data for {ticker}...")
    stock = yf.Ticker(ticker)
    df = stock.history(period=period)
    return df

# Step 2: Calculate key metrics
def calculate_metrics(df):
    """Calculate important stock metrics"""
    current_price = df['Close'].iloc[-1]
    prev_price = df['Close'].iloc[0]
    change = current_price - prev_price
    change_percent = (change / prev_price) * 100
    
    high_52week = df['High'].max()
    low_52week = df['Low'].min()
    avg_volume = df['Volume'].mean()
    
    return {
        'Current Price': f"₹{current_price:.2f}",
        'Change': f"₹{change:.2f} ({change_percent:.2f}%)",
        '52-Week High': f"₹{high_52week:.2f}",
        '52-Week Low': f"₹{low_52week:.2f}",
        'Avg Volume': f"{int(avg_volume):,}"
    }

# Step 3: Create visualizations
def create_price_chart(df, ticker):
    """Create interactive price chart"""
    fig = go.Figure()
    
    # Add price line
    fig.add_trace(go.Scatter(
        x=df.index,
        y=df['Close'],
        mode='lines',
        name='Close Price',
        line=dict(color='#00ff00', width=2)
    ))
    
    # Add moving averages
    df['MA20'] = df['Close'].rolling(window=20).mean()
    df['MA50'] = df['Close'].rolling(window=50).mean()
    
    fig.add_trace(go.Scatter(
        x=df.index,
        y=df['MA20'],
        mode='lines',
        name='20-Day MA',
        line=dict(color='orange', width=1, dash='dash')
    ))
    
    fig.add_trace(go.Scatter(
        x=df.index,
        y=df['MA50'],
        mode='lines',
        name='50-Day MA',
        line=dict(color='red', width=1, dash='dash')
    ))
    
    # Update layout
    fig.update_layout(
        title=f'{ticker} Stock Price Analysis',
        xaxis_title='Date',
        yaxis_title='Price (₹)',
        template='plotly_dark',
        hovermode='x unified',
        height=500
    )
    
    return fig

def create_volume_chart(df, ticker):
    """Create volume chart"""
    fig = go.Figure()
    
    colors = ['red' if close < open else 'green' 
              for close, open in zip(df['Close'], df['Open'])]
    
    fig.add_trace(go.Bar(
        x=df.index,
        y=df['Volume'],
        name='Volume',
        marker_color=colors
    ))
    
    fig.update_layout(
        title=f'{ticker} Trading Volume',
        xaxis_title='Date',
        yaxis_title='Volume',
        template='plotly_dark',
        height=300
    )
    
    return fig

# MAIN EXECUTION
print("\n🚀 Running Stock Analysis...\n")

# Example: Analyze Reliance (you can change to any Indian stock)
# Indian stocks: Add .NS (NSE) or .BO (BSE)
# Examples: RELIANCE.NS, TCS.NS, INFY.NS, HDFCBANK.NS, ITC.NS

ticker = "ITC.NS"  # Change this to any stock you want
period = "2y"  # Change to: 1mo, 3mo, 6mo, 1y, 2y

# Get data
df = get_stock_data(ticker, period)

# Calculate metrics
metrics = calculate_metrics(df)

# Display metrics
print("📈 KEY METRICS:")
print("-" * 50)
for key, value in metrics.items():
    print(f"{key:20s}: {value}")

# Create charts
print("\n📊 Generating charts...")
price_chart = create_price_chart(df, ticker)
volume_chart = create_volume_chart(df, ticker)

# Show charts
price_chart.show()
volume_chart.show()

print("\n✅ Analysis complete!")
print(f"\nData analyzed: {len(df)} days")
print(f"Period: {df.index[0].strftime('%Y-%m-%d')} to {df.index[-1].strftime('%Y-%m-%d')}")


# In[ ]:




