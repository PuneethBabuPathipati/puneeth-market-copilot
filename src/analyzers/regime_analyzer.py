def determine_regime(changes):

    score = 0
    reasons = []

    nasdaq = changes.get("NASDAQ", 0)
    sp500 = changes.get("S&P500", 0)
    brent = changes.get("BRENT", 0)
    bitcoin = changes.get("BITCOIN", 0)
    gold = changes.get("GOLD", 0)

    if nasdaq > 0:
        score += 2
        reasons.append("Nasdaq positive")

    if sp500 > 0:
        score += 2
        reasons.append("S&P500 positive")

    if bitcoin > 0:
        score += 1
        reasons.append("Bitcoin positive")

    if brent < -2:
        score += 1
        reasons.append("Oil falling")

    if gold > 1:
        score -= 1
        reasons.append("Gold strengthening")

    if score >= 4:
        regime = "RISK ON"
    elif score <= 0:
        regime = "RISK OFF"
    else:
        regime = "NEUTRAL"

    confidence = min(abs(score) * 15 + 40, 90)

    return {
        "regime": regime,
        "confidence": confidence,
        "reasons": reasons
    }
