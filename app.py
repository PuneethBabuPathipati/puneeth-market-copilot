import os
import yfinance as yf
import requests
from src.analyzers.regime_analyzer import determine_regime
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

regime_result = determine_regime(changes)

regime = regime_result["regime"]

confidence = regime_result["confidence"]

reasons = "\n".join(
    [f"• {reason}" for reason in regime_result["reasons"]]
)

market_text = "\n".join(market_summary)

report = f"""
📈 PUNEETH MARKET COPILOT

MARKET REGIME

{regime}

Confidence: {confidence}%

Why:

{reasons}

--------------------------

GLOBAL SNAPSHOT

{market_text}

--------------------------

TODAY'S FOCUS

1. Look for confirmation of regime.

2. Track Gift Nifty before market open.

3. Identify strongest sectors.

4. Avoid excessive positions before confirming trend.

Version: V0.3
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
