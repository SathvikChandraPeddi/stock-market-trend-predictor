from flask import Flask, jsonify, render_template
import sys
import os

# Ensure src modules can be imported
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.data_loader import get_stock_data
from src.predict import generate_mock_predictions

app = Flask(__name__, template_folder="templates", static_folder="static")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/stock-data/<ticker>")
def stock_data(ticker):
    try:
        # 1. Fetch historical data
        df = get_stock_data(ticker, period="1y")
        
        # Calculate summary statistics
        current_price = df['Close'].iloc[-1]
        highest_price = df['High'].max()
        lowest_price = df['Low'].min()
        average_price = df['Close'].mean()
        trading_days = len(df)
        
        # 2. Get predictions and forecast
        predictions_data = generate_mock_predictions(df)
        
        # Prepare response
        response = {
            "historical": {
                "dates": df['Date'].tolist(),
                "prices": df['Close'].tolist(),
                "summary": {
                    "current": round(float(current_price), 2),
                    "highest": round(float(highest_price), 2),
                    "lowest": round(float(lowest_price), 2),
                    "average": round(float(average_price), 2),
                    "trading_days": int(trading_days)
                }
            },
            "predictions": predictions_data
        }
        
        return jsonify(response)
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True, port=5000)
