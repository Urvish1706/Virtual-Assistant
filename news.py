import feedparser
import requests

def get_news():
    try:
        response = requests.get(
            "https://news.google.com/rss?hl=en-IN&gl=IN&ceid=IN:en",
            timeout=10
        )
        response.raise_for_status()
        feed = feedparser.parse(response.content)

        headlines = [
            f"{i}. {entry.title}"
            for i, entry in enumerate(feed.entries[:5], 1)
        ]

        return "\n\n".join(headlines) or "No news available."

    except Exception:
        return "Unable to fetch latest news."