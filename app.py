import streamlit as st
from data_fetcher import fetch_stock_data, fetch_stock_info, compute_indecators, get_summary_stats
from charts import candlestick_chart, rsi_chart, macd_chart, volume_chart, returns_histogram

st.set_page_config(
    page_title = "Stock Dashboard",
    page_icon = "📈",
    layout = "wide",
)
st.title("📈 Stock Market Dashboard")
st.caption("Real-time data powered by Yahoo Finance")


# Sidebar Controls
with st.sidebar:
    st.header("Settings")
    ticker = st.text_input(
        "Ticker Symbol",
        value = "AAPL",
        help = "Example: AAPL, TSLA, INFY.NS, RELIANCE.NS",
    ).upper().strip()

    period = st.selectbox(
        "Time Period",
        options = ["1mo", "3mo", "6mo", "1yr", "2yr", "5yr"],
        index = 2,
    )
    compare_ticker = st.text_input(
        "Compare eith (optional)",
        value = "",
        placeholder="e.g. MSFT",
    ).upper().strip()

    show_sma = st.checkbox("Show SMA 20 / 50", value = True)
    show_rsi = st.checkbox("Show RSI", value=True)
    show_macd = st.checkbox("Show MACD", value=True)
    analyze_btn = st.button("Analyze", type="primary", use_container_width=True)


# Main Logic
if "data" not in st.session_state or analyze_btn:
    with st.spinner(f"Fetch data for {ticker}..."):
        try:
            raw_df = fetch_stock_data(ticker, period)
            df = compute_indecators(raw_df)
            info = fetch_stock_info(ticker)
            stats = get_summary_stats(df)

            st.session_state["data"] = df
            st.session_state["info"] = info
            st.session_state["stats"] = stats
            st.session_state["ticker"] = ticker

        except Exception as e:
            st.error(f"Could not fetch data: {e}")
            st.stop()

df = st.session_state["data"]
info = st.session_state["info"]
stats = st.session_state["stats"]
ticker = st.session_state["ticker"]

# Company header
st.subheader(info["name"])
col_info = st.columns(3)
col_info[0].caption(f"Sector: **{info['sector']}**")
col_info[1].caption(f"Industry: **{info['industry']}**")

if info["market_cap"]:
    cap = info["market_cap"]
    cap_str = f"${cap/1e12:.2f}T" if cap > 1e12 else f"${cap/1e9:.2f}B"
    col_info[2].caption(f"Market Cap: **{cap_str}**")
st.divider()


# Metric Cards
m1, m2, m3, m4, m5 = st.columns(5)
m1.metric(
    "Current Price",
    f"${stats['current_price']}",
    delta = f"{stats['pct_change']}%",
)
m2. metric("52w High", f"${info['52w_high']}")
m3. metric("52w Low", f"${info['52w_low']}")
m4. metric("Avg Volume (20d)", f"${stats['avg_volume']:,}")
m5. metric("Volatility (σ)", f"${stats['volatility']}%")

st.divider()


# Charts

# Candlestick
fig_candle = candlestick_chart(df, ticker)
if not show_sma:
    fig_candle.data = (fig_candle.data[0],)
st.plotly_chart(fig_candle, use_container_width=True)

# Volume
st.plotly_chart(volume_chart(df), use_container_width=True)

# RSI & MACD side by side
if show_rsi or show_macd:
    left, right = st.columns(2)
    if show_rsi:
        left.plotly_chart(rsi_chart(df), use_container_width=True)
    if show_macd:
        right.plotly_chart(macd_chart(df), use_container_width=True)

#Returns distribution
st.plotly_chart(returns_histogram(df), use_container_width=True)


# Compare section
if compare_ticker:
    st.divider()
    st.subheader(f"Comparison: {ticker} vs {compare_ticker}")
    try:
        df2 = fetch_stock_data(compare_ticker, period)
        import plotly.graph_objects as go

        n1 = (df["close"] / df["close"].iloc[0]) * 100
        n2 = (df2["close"] / df2["close"].iloc[0]) * 100

        fig_cmp = go.Figure()
        fig_cmp.add_trace(go.Scatter(x=df.index, y=n1, name=ticker, line = dict(color="#3b82f6")))
        fig_cmp.add_trace(go.Scatter(x=df2.index, y=n2, name=compare_ticker, line=dict(color="#f59e0b")))
        fig_cmp.update_layout(
            title = "Normalised Price Performance (base = 100)",
            yaxis_title = "Index",
            plot_bgcolor = "rgba(0,0,0,0)",
            paper_bgcolor = "rgba(0,0,0,0)",
            hovermode = "x unified",
        )
        st.plotly_chart(fig_cmp, use_container_width=True)
    
    except Exception as e:
        st.warning(f"Could not load comparison data: {e}")


# Raw data table
with st.expander("View raw data"):
    st.dataframe(
        df[["open","high","low","close","volume","sma_20","sma_50","rsi_14","macd"]].tail(30), use_container_width=True,
    )

st.caption("Data source: Yahoo Finance via yfinance. Not financial advice.")