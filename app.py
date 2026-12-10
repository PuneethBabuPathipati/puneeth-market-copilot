import os
import yfinance as yf
import requests

from save_history import save_market_data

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
changes = {}

for name, ticker in symbols.items():

    try:
        data = yf.Ticker(ticker).history(period="2d")

        if len(data) >= 2:

            prev_close = data["Close"].iloc[-2]
            latest_close = data["Close"].iloc[-1]

            change_pct = (
                (latest_close - prev_close)
                / prev_close
            ) * 100

            change_pct = round(change_pct, 2)

            changes[name] = change_pct

            market_summary.append(
                f"{name}: {change_pct}%"
            )

    except Exception as e:

        market_summary.append(
            f"{name}: Data unavailable"
        )

        print(f"Error fetching {name}: {e}")

# Save Historical Data

save_market_data(
    changes.get("S&P500", 0),
    changes.get("NASDAQ", 0),
    changes.get("DOW", 0),
    changes.get("GOLD", 0),
    changes.get("BRENT", 0),
    changes.get("BITCOIN", 0)
)

# Basic Regime Detection

positive_count = sum(
    1 for value in changes.values() if value > 0
)

negative_count = sum(
    1 for value in changes.values() if value < 0
)

if positive_count >= 5:
    regime = "RISK ON"
elif negative_count >= 5:
    regime = "RISK OFF"
else:
    regime = "NEUTRAL"

market_text = "\n".join(market_summary)

report = f"""
📈 PUNEETH MARKET COPILOT

MARKET REGIME

{regime}

GLOBAL SNAPSHOT
----------------

{market_text}

WHY IT MATTERS

Current analysis is based on global market movement.

Memory collection is enabled.

Historical data is now being stored for future analysis.

TODAY'S TASKS

✅ Review overnight markets

✅ Check Gift Nifty before open

✅ Observe first 15 min range

✅ Focus on strongest sectors

✅ Risk max 1% per trade

Version: V0.2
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
