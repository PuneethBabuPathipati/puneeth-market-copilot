import csv
from datetime import date

def save_events(events):

    with open(
        "events.csv",
        "a",
        newline=""
    ) as file:

        writer = csv.writer(file)

        for event in events:

            writer.writerow([
                str(date.today()),
                event["headline"],
                event["category"],
                event["importance"]
            ])
