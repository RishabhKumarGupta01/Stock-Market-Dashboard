# 📈 Stock Market Dashboard

A real-time interactive stock analysis dashboard built with Python, Pandas, and Streamlit.

## Features

- Live OHLCV data via Yahoo Finance (yfinance)
- Technical indicators: SMA 20/50, EMA 20, RSI 14, MACD
- Interactive candlestick chart with Plotly
- Volume, RSI, MACD, and Returns distribution charts
- Metric cards: current price, 52W high/low, volatility
- Multi-stock comparison (normalised performance)
- Raw data table with export option

## Tech Stack

| Library     | Purpose                          |
|-------------|----------------------------------|
| `yfinance`  | Fetch historical stock data      |
| `pandas`    | Data manipulation & indicators   |
| `numpy`     | Numerical calculations           |
| `plotly`    | Interactive charts               |
| `streamlit` | Web UI / dashboard framework     |

## Setup

```bash
# 1. Clone / download this folder
cd stock_dashboard

# 2. Install dependencies
pip install yfinance pandas numpy plotly streamlit

# 3. Run the app
streamlit run app.py
```

Open `http://localhost:8501` in your browser.

## Usage

- Enter any ticker in the sidebar (e.g. `AAPL`, `TSLA`, `RELIANCE.NS`)
- Select time period (1 month to 5 years)
- Optionally add a second ticker to compare
- Toggle indicators on/off
- Click **Analyze**

## Project Structure

```
stock_dashboard/
├── app.py            ← Main Streamlit app
├── data_fetcher.py   ← yfinance data + indicator calculations
├── charts.py         ← Plotly chart functions
└── README.md
```

## What This Demonstrates

- Real API integration (Yahoo Finance)
- Financial data analysis with Pandas & NumPy
- Technical indicator implementation from scratch (RSI, MACD)
- Interactive data visualisation with Plotly
- Web app deployment with Streamlit
- Clean modular code structure