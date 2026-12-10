
def classify_event(headline):

    headline_lower = headline.lower()

    if any(word in headline_lower for word in [
        "fed",
        "inflation",
        "interest rate",
        "cpi"
    ]):
        return ("MACRO", 9)

    if any(word in headline_lower for word in [
        "oil",
        "crude",
        "opec"
    ]):
        return ("COMMODITY", 8)

    if any(word in headline_lower for word in [
        "nvidia",
        "apple",
        "microsoft",
        "google",
        "amazon"
    ]):
        return ("GLOBAL TECH", 7)

    return ("GENERAL", 5)
