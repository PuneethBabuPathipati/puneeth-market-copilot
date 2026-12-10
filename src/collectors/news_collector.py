
import feedparser

RSS_FEEDS = [
    "https://feeds.reuters.com/reuters/businessNews",
]

def get_headlines():

    headlines = []

    for url in RSS_FEEDS:

        try:

            feed = feedparser.parse(url)

            for entry in feed.entries[:20]:

                headlines.append(
                    entry.title
                )

        except Exception as e:

            print(
                f"RSS Error: {e}"
            )

    return headlines
