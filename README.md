# 📈 Stock Market Trend Predictor

A full-stack web application that fetches real-time stock data, visualizes historical price trends, and generates a **7-day price forecast** using an LSTM-based prediction model — all in an interactive dark-themed dashboard.

![App Screenshot](images/app_screenshot.png)

---

## 🚀 Live Demo

> Run locally by following the steps below.

---

## ✨ Features

- 🔍 **Real-time Stock Data** — Fetches historical OHLCV data via `yfinance` for any ticker symbol
- 📊 **Interactive Charts** — Powered by Plotly.js with dark-themed, responsive visualizations
- 🤖 **LSTM Forecasting** — Generates a 7-day price forecast based on historical trend analysis
- 📉 **KPI Dashboard** — Displays Current Price, Highest, Lowest, and Average price at a glance
- 🧠 **AI Insight** — Provides a natural language summary of the stock's momentum and trend direction
- 📐 **Model Metrics** — Shows RMSE, MAE, Training Loss, and Validation Loss
- 🌑 **Dark UI** — Premium dark-themed interface with smooth, modern design

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| **Backend** | Python, Flask |
| **Data Source** | yfinance (Yahoo Finance API) |
| **ML / Prediction** | NumPy, Pandas, Scikit-learn, Keras/TensorFlow (LSTM) |
| **Frontend** | HTML, CSS, Vanilla JavaScript |
| **Charts** | Plotly.js |
| **Model Storage** | Keras `.keras` format |

---

## 📁 Project Structure

```
stock-market-trend-predictor/
│
├── app.py                  # Flask app — API routes and server entry point
│
├── src/
│   ├── data_loader.py      # Fetches stock data using yfinance
│   ├── predict.py          # LSTM prediction & 7-day forecasting logic
│   ├── preprocessing.py    # Data preprocessing utilities
│   └── train_model.py      # Model training script
│
├── templates/
│   └── index.html          # Main frontend HTML template
│
├── static/
│   ├── css/style.css       # Dark-themed custom styles
│   └── js/main.js          # Plotly charts & API fetch logic
│
├── models/
│   └── lstm_stock_model.keras  # Pre-trained LSTM model
│
├── data/
│   └── raw_data.csv        # Sample raw data for training
│
├── notebooks/
│   └── stock_prediction.ipynb  # Jupyter notebook for EDA & prototyping
│
├── images/
│   ├── app_screenshot.png
│   └── prediction_graph.png
│
├── requirements.txt
└── .gitignore
```

---

## ⚙️ Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/SathvikChandraPeddi/stock-market-trend-predictor.git
cd stock-market-trend-predictor
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the App

```bash
python app.py
```

### 4. Open in Browser

```
http://127.0.0.1:5000
```

---

## 📦 Requirements

```
Flask
yfinance
pandas
numpy
scikit-learn
tensorflow
keras
```

Install all at once:
```bash
pip install flask yfinance pandas numpy scikit-learn tensorflow keras
```

---

## 🔌 API Endpoints

| Endpoint | Method | Description |
|---|---|---|
| `/` | GET | Serves the main dashboard UI |
| `/api/stock-data/<ticker>` | GET | Returns historical data + predictions for a given ticker |

### Example API Response

```json
{
  "historical": {
    "dates": ["2024-01-01", "..."],
    "prices": [182.5, "..."],
    "summary": {
      "current": 210.62,
      "highest": 237.23,
      "lowest": 164.08,
      "average": 198.43,
      "trading_days": 252
    }
  },
  "predictions": {
    "actual": { "dates": [...], "prices": [...] },
    "predicted": { "dates": [...], "prices": [...] },
    "forecast": { "dates": [...], "prices": [...] },
    "metrics": {
      "rmse": 3.14,
      "mae": 2.87,
      "train_loss": 0.0412,
      "val_loss": 0.0453
    },
    "insight": "Recent price movement shows an upward trend..."
  }
}
```

---

## 📊 How It Works

1. **Data Fetching** — `data_loader.py` uses `yfinance` to pull 1 year of historical OHLCV data for the selected ticker
2. **Prediction** — `predict.py` runs an LSTM-based model over the last 60 trading days to:
   - Compare actual vs. predicted prices
   - Generate a **7-day future forecast** using trend continuation
   - Compute RMSE and MAE metrics
3. **Visualization** — The frontend fetches the `/api/stock-data/<ticker>` endpoint and renders:
   - A **Historical Price Chart** (full 1-year view)
   - An **LSTM Forecast Chart** (actual vs. predicted + 7-day forecast)
4. **AI Insight** — A natural language summary is generated based on the detected momentum (bullish/bearish)

---

## 🖼️ Screenshots

| Dashboard | Prediction Chart |
|---|---|
| ![App](images/app_screenshot.png) | ![Prediction](images/prediction_graph.png) |

---

## 🤝 Contributing

Pull requests are welcome! For major changes, please open an issue first to discuss what you'd like to change.

1. Fork the repo
2. Create your feature branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m 'Add some feature'`
4. Push to the branch: `git push origin feature/your-feature`
5. Open a Pull Request

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

## 👤 Author

**Sathvik Chandra Peddi**  
[GitHub](https://github.com/SathvikChandraPeddi)
