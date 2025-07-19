import feedparser
from datetime import datetime

# Helper function to parse a single RSS feed
def parse_rss_feed(url: str) -> list[dict]:
    """
    Parse an RSS feed URL and return a list of articles.

    Args:
        url (str): The RSS feed URL.

    Returns:
        list[dict]: A list of articles with keys 'title', 'url', 'published_at', 'source', and 'summary'.
    """
    feed = feedparser.parse(url)
    articles = []
    for entry in feed.entries:
        article = {
            'title': entry.title,
            'url': entry.link,
            'published_at': datetime(*entry.published_parsed[:6]) if 'published_parsed' in entry else None,
            'source': feed.feed.title,
            'summary': entry.summary if 'summary' in entry else ''
        }
        articles.append(article)
    return articles

# Utility function to get articles from multiple RSS feeds
def get_all_rss_articles(urls: list[str]) -> list[dict]:
    """
    Fetch articles from multiple RSS feed URLs.

    Args:
        urls (list[str]): A list of RSS feed URLs.

    Returns:
        list[dict]: A combined list of articles from all feeds.
    """
    all_articles = []
    for url in urls:
        all_articles.extend(parse_rss_feed(url))
    return all_articles

# Testing is advised to validate field extraction and date parsing across formats. 