import yfinance as yf
import pandas as pd
import numpy as np
def fetch_stock_data(ticker: str, period: str = "6mo") -> pd.DataFrame:
    stock = yf.Ticker(ticker)
    df = stock.history(period=period)
    
    if df.empty:
        raise ValueError(f"No data found from: {ticker}")
    df.index = pd.to_datetime(df.index)
    df = df[["Open", "High", "Low", "Close", "Volume"]]
    df.columns = ["open", "high", "low", "close", "volume"]
    return df

def fetch_stock_info(ticker: str) -> dict:
    stock = yf.Ticker(ticker)
    info = stock.info
    return {
        "name": info.get("longName", ticker),
        "sector": info.get("sector", "N/A"),
        "industry": info.get("industry", "N/A"),
        "market_cap": info.get("marcketCap", 0),
        "pe_ratio": info.get("trailingPE", 0),
        "52w_high": info.get("fiftyTwoWeekHigh", None),
        "52w_low": info.get("fiftyTwoWeekLow", None),
        "dividend": info.get("dividendYield", None),
        "currency": info.get("currency", "USD"),
    }

def compute_indecators(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    # Simple Moving Averages
    df["sma_20"] = df["close"].rolling(window=20).mean()
    df["sma_50"] = df["close"].rolling(window=50).mean()

    # Exponential Moving Average
    df["ema_20"] = df["close"].ewm(span=2, adjust=False).mean()


    # RSI (Telative Strength Index) - 14 days
    delta = df["close"].diff()
    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)
    avg_gain = gain.rolling(window=14).mean()
    avg_loss = loss.rolling(window=14).mean()
    rs = avg_gain / avg_loss
    df["rsi_14"] = 100 - (100 / (1 + rs))

    # MACD (12 days EMA minus 26 days EMA) and signal line (9 days EMA of MACD)
    ema_12 = df["close"].ewm(span=12, adjust=False).mean()
    ema_26 = df["close"].ewm(span=26, adjust=False).mean()
    df["macd"] = ema_12 - ema_26
    df["signal"] = df["macd"].ewm(span=9, adjust=False).mean()
    

    # Daily percentage return
    df["daily_return"] = df["close"].pct_change() * 100

    return df

def get_summary_stats(df: pd.DataFrame) -> dict:
    latest = df["close"].iloc[-1]
    prev = df["close"].iloc[-2]
    change = latest - prev
    pct_chg = (change / prev) * 100

    return{
        "current_price": round(latest, 2),
        "change": round(change, 2),
        "pct_change": round(pct_chg, 2),
        "avg_volume": int(df["volume"].tail(20).mean()),
        "volatility": round(df["daily_return"].std(), 2),
        "max_price": round(df["close"].max(), 2),
        "min_price": round(df["close"].min(), 2),
    }