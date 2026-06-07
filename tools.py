import yfinance as yf
import pandas_ta as ta
from langchain.tools import tool

@tool
def get_price(ticker: str) -> str:
    """Get latest price, 5-day change, and volume."""
    s = yf.Ticker(ticker)
    h = s.history(period="5d")
    chg = ((h['Close'].iloc[-1]/h['Close'].iloc[0])-1)*100
    vol = int(h['Volume'].iloc[-1])
    return f"{ticker} close: {h['Close'].iloc[-1]:.2f} | 5d change: {chg:.2f}% | vol: {vol:,}"

@tool
def get_rsi(ticker: str) -> str:
    """Get 14-day RSI — overbought/oversold signal."""
    h = yf.Ticker(ticker).history(period="60d")
    rsi = ta.rsi(h['Close'], length=14).iloc[-1]
    signal = "Overbought" if rsi > 70 else "Oversold" if rsi < 30 else "Neutral"
    return f"RSI(14): {rsi:.1f} — {signal}"

@tool
def get_macd(ticker: str) -> str:
    """Get MACD crossover signal — trend direction."""
    h = yf.Ticker(ticker).history(period="120d")
    macd = ta.macd(h['Close'])
    line = macd['MACD_12_26_9'].iloc[-1]
    signal = macd['MACDs_12_26_9'].iloc[-1]
    cross = "Bullish crossover" if line > signal else "Bearish crossover"
    return f"MACD: {line:.3f} | Signal: {signal:.3f} — {cross}"

@tool
def get_moving_averages(ticker: str) -> str:
    """Get 20 and 50 day moving averages vs current price."""
    h = yf.Ticker(ticker).history(period="90d")
    price = h['Close'].iloc[-1]
    ma20 = h['Close'].rolling(20).mean().iloc[-1]
    ma50 = h['Close'].rolling(50).mean().iloc[-1]
    trend = "Bullish" if price > ma50 else "Bearish"
    return f"Price: {price:.2f} | MA20: {ma20:.2f} | MA50: {ma50:.2f} | Trend: {trend}"

@tool
def get_fundamentals(ticker: str) -> str:
    """Get key fundamental data: P/E, EPS, market cap, sector."""
    info = yf.Ticker(ticker).info
    return (f"Sector: {info.get('sector','N/A')} | "
            f"P/E: {info.get('trailingPE','N/A')} | "
            f"EPS: {info.get('trailingEps','N/A')} | "
            f"Market Cap: {info.get('marketCap','N/A'):,}")

@tool
def get_news(ticker: str) -> str:
    """Get latest news headlines for a ticker."""
    news = yf.Ticker(ticker).news[:4]
    return "\n".join([f"- {n['content']['title']}" for n in news])

TOOLS = [get_price, get_rsi, get_macd, get_moving_averages,
         get_fundamentals, get_news]