import csv
from datetime import date

def save_market_data(
    sp500,
    nasdaq,
    dow,
    gold,
    brent,
    bitcoin
):

    with open("history.csv", "a", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            str(date.today()),
            sp500,
            nasdaq,
            dow,
            gold,
            brent,
            bitcoin
        ])
