import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta

def get_stock_data(ticker_symbol: str, period: str = "1y") -> pd.DataFrame:
    """
    Fetches historical stock data using yfinance.
    
    Args:
        ticker_symbol: The stock ticker (e.g., AAPL, TSLA).
        period: The period to fetch data for (e.g., '1mo', '1y', '5y').
        
    Returns:
        pd.DataFrame containing Date, Open, High, Low, Close, Volume.
    """
    ticker = yf.Ticker(ticker_symbol)
    df = ticker.history(period=period)
    
    if df.empty:
        raise ValueError(f"No data found for ticker {ticker_symbol}")
        
    # Reset index to make Date a column and format it as string for JSON serialization
    df = df.reset_index()
    # Handle timezone awareness (yfinance returns tz-aware datetime)
    if df['Date'].dt.tz is not None:
         df['Date'] = df['Date'].dt.tz_convert(None)
    df['Date'] = df['Date'].dt.strftime('%Y-%m-%d')
    
    return df[['Date', 'Open', 'High', 'Low', 'Close', 'Volume']]
