import numpy as np
import pandas as pd
from datetime import datetime, timedelta

def generate_mock_predictions(df: pd.DataFrame) -> dict:
    """
    Generates mock LSTM predictions for demonstration purposes.
    
    Args:
        df: DataFrame with historical data from data_loader.
        
    Returns:
        Dictionary with historical predictions, future forecast, and metrics.
    """
    # Simulate historical predictions (say, last 60 days)
    # The "prediction" will just be a smoothed version of the close price + some noise
    close_prices = df['Close'].values
    dates = df['Date'].values
    
    # Let's say we predict the last 60 days of the dataset
    lookback = min(60, len(df))
    actual_recent = close_prices[-lookback:]
    dates_recent = dates[-lookback:]
    
    # Mock prediction: moving average-ish + noise
    predicted_recent = actual_recent * np.random.uniform(0.98, 1.02, size=len(actual_recent))
    
    # Generate 7-day forecast
    last_date = datetime.strptime(dates[-1], '%Y-%m-%d')
    forecast_dates = [(last_date + timedelta(days=i)).strftime('%Y-%m-%d') for i in range(1, 8)]
    
    # Simple trend continuation for forecast
    last_price = actual_recent[-1]
    trend = (actual_recent[-1] - actual_recent[0]) / len(actual_recent)
    forecast_prices = [last_price + (trend * i) + np.random.normal(0, last_price*0.01) for i in range(1, 8)]
    
    # Determine trend for AI insight
    trend_direction = "upward" if trend > 0 else "downward"
    momentum = "bullish" if trend > 0 else "bearish"
    insight = (f"Recent price movement shows an {trend_direction} trend. "
               f"Based on the previous {lookback} trading days, "
               f"the model forecasts continued {momentum} momentum.")
    
    # Mock Metrics
    rmse = np.sqrt(np.mean((actual_recent - predicted_recent)**2))
    mae = np.mean(np.abs(actual_recent - predicted_recent))
    
    return {
        "actual": {
            "dates": dates_recent.tolist(),
            "prices": actual_recent.tolist()
        },
        "predicted": {
            "dates": dates_recent.tolist(),
            "prices": predicted_recent.tolist()
        },
        "forecast": {
            "dates": forecast_dates,
            "prices": forecast_prices
        },
        "metrics": {
            "rmse": round(float(rmse), 2),
            "mae": round(float(mae), 2),
            "train_loss": 0.0412,
            "val_loss": 0.0453
        },
        "insight": insight
    }
