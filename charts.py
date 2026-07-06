import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd

_LAYOUT = dict(
    plot_bgcolor = "rgba(0,0,0,0)",
    paper_bgcolor = "rgba(0,0,0,0)",
    font = dict(family="Inter, sans-serif", size=13),
    margin = dict(l=10, r=10, t=30, b=10),
    legend = dict(orientation="h", yanchor="bottom", y=1.02, x=0),
    hovermode = "x unified",
)

def candlestick_chart(df: pd.DataFrame, ticker: str) -> go.Figure:
    fig = go.Figure()
    fig.add_trace(go.Candlestick(
        x = df.index,
        open = df["open"],
        high = df["high"],
        low = df["low"],
        close = df["close"],
        name = ticker,
        increasing_line_color = "#22c55e",
        decreasing_line_color = "#ef4444",
    ))
    
    if "sma_20" in df.columns:
        fig.add_trace(go.Scatter(
            x = df.index, y = df["sma_20"],
            name = "SMA 20", line = dict(color="#3b82f6", width=1.5, dash="solid"),
        ))

    if "sma_50" in df.columns:
        fig.add_trace(go.Scatter(
            x = df.index, y = df["sma_50"],
            name = "SMA 50", line = dict(color="#f59e0b", width=1.5, dash="dot"),
        ))
        fig.update_layout(
            **_LAYOUT,
            title = f"{ticker} - Price & Moving Averages",
            yaxis_title = "Price",
            xaxis_rangeslider_visible = False,
        )
        return fig
    

def rsi_chart(df: pd.DataFrame) -> go.Figure:
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x = df.index, y = df["rsi_14"],
        name = "RSI 14", line = dict(color="#8b5cf6", width=2),
        fill = "tozeroy", fillcolor = "rgba(139, 92, 246, 0.07)",
    ))
    fig.add_hline(y=70, line=dict(color="#ef4444", width=1, dash="dash"), annotation_text="Overbought (70)")
    fig.add_hline(y=30, line=dict(color="#22c55e", width=1, dash="dash"), annotation_text="Oversold (30)")
    fig.update_layout(
        **_LAYOUT,
        title = "RSI (14)",
        yaxis = dict(title="RSI", range=[0, 100]),
    )
    return fig


def macd_chart(df: pd.DataFrame) -> go.Figure:
    histogram_colors = [
        "#22c55e" if v >= 0 else "#ef4444"
        for v in (df["macd"] - df["signal"])
    ]
    fig = go.Figure()
    fig.add_trace(go.Bar(
        x = df.index, y = df["macd"] - df["signal"],
        name = "Histogram", marker_color = histogram_colors, opacity=0.6,
    ))
    fig.add_trace(go.Scatter(
        x = df.index, y = df["macd"],
        name = "MACD", line = dict(color="#3b82f6", width=2),
    ))
    fig.add_trace(go.Scatter(
        x = df.index, y = df["signal"],
        name = "Signal", line = dict(color="#f59e0b", width=1.5, dash="dot"),
    ))
    fig.update_layout(
        **_LAYOUT,
        title = "MACD",
    )
    return fig


def volume_chart(df: pd.DataFrame) -> go.Figure:
    colors = [
        "#22c55e" if df["close"].iloc[i] >= df["open"].iloc[i] else "#ef4444"
        for i in range(len(df))
    ]
    fig = go.Figure(go.Bar(
        x = df.index, y = df["volume"],
        name = "Volume", marker_color = colors, opacity = 0.75,
    ))
    fig.update_layout(
        **_LAYOUT,
        title = "Volume",
        yaxis_title = " Shares"
    )
    return fig


def returns_histogram(df: pd.DataFrame) -> go.Figure:
    returns = df["daily_return"].dropna()
    fig = go.Figure(go.Histogram(
        x = returns, nbinsx = 40,
        marker_color = "#3b82f6", opacity=0.75,
        name = "Daily Returns",
    ))
    fig.add_vline(x = 0, line = dict(color = "#ef4444", dash = "dash", width = 1))
    fig.update_layout(
        **_LAYOUT,
        title = "Daily Returns Distribution (%)",
        xaxis_title = "Retrun (%)",
        yaxis_title = "Count",
    )
    return fig