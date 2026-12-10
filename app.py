import os
import yfinance as yf
from openai import OpenAI
from save_history import save_market_data
import requests

# Secrets
OPENAI_API_KEY = os.environ["OPENAI_API_KEY"]
TELEGRAM_BOT_TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]
TELEGRAM_CHAT_ID = os.environ["TELEGRAM_CHAT_ID"]

client = OpenAI(api_key=OPENAI_API_KEY)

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
changes = {}
for name, ticker in symbols.items():
    data = yf.Ticker(ticker).history(period="2d")

    if len(data) >= 2:
        prev_close = data["Close"].iloc[-2]
        latest_close = data["Close"].iloc[-1]

        change_pct = ((latest_close - prev_close) / prev_close) * 100
        changes[name] = round(change_pct, 2)
        market_summary.append(
            f"{name}: {change_pct:.2f}%"
        )

market_text = "\n".join(market_summary)

prompt = f"""
You are Puneeth Market Copilot.

Analyze the following market data:

{market_text}

Create:

1. Market Mood
2. Key Observations
3. Sectors likely strong
4. Sectors likely weak
5. Top 3 priorities for today
6. Intraday checklist

Keep under 400 words.
"""

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ]
)

report = response.choices[0].message.content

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
