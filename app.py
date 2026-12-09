import os
import yfinance as yf
import requests

# Secrets
TELEGRAM_BOT_TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
TELEGRAM_CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]


# Market Data
symbols = {
    "S&P500": "^GSPC",
    "NASDAQ": "^IXIC",
    "DOW": "^DJI",
    "NIKKEI": "^N225",
    "GOLD": "GC=F",
    "BRENT": "BZ=F",
    "BITCOIN": "BTC-USD"
}

market_summary = []

for name, ticker in symbols.items():
    data = yf.Ticker(ticker).history(period="2d")

    if len(data) >= 2:
        prev_close = data["Close"].iloc[-2]
        latest_close = data["Close"].iloc[-1]

        change_pct = ((latest_close - prev_close) / prev_close) * 100

        market_summary.append(
            f"{name}: {change_pct:.2f}%"
        )

market_text = "\n".join(market_summary)

positive = 0
negative = 0

for item in market_summary:

    if "-" in item:
        negative += 1
    else:
        positive += 1

if positive > negative:
    mood = "Bullish"
elif negative > positive:
    mood = "Bearish"
else:
    mood = "Neutral"

report = f"""
📈 Puneeth Market Copilot

Market Mood: {mood}

Global Snapshot
----------------

{market_text}

Today's Checklist

✅ Review overnight markets

✅ Monitor Gift Nifty

✅ Wait for opening range

✅ Focus on strong sectors

✅ Risk maximum 1% per trade

Keep emotions out of trading.
"""

telegram_url = (
    f"https://api.telegram.org/bot"
    f"{TELEGRAM_BOT_TOKEN}/sendMessage"
)

requests.post(
    telegram_url,
    data={
        "chat_id": TELEGRAM_CHAT_ID,
        "text": report
    }
)

print(report)
