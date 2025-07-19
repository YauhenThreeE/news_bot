import pytest
from unittest.mock import patch
from scraping.rss_parser import get_all_rss_articles

@patch('scraping.rss_parser.feedparser.parse')
def test_get_all_rss_articles(mock_parse):
    """
    Test get_all_rss_articles() to ensure it returns a list of dictionaries with required fields.
    """
    # Mock feedparser.parse to return a fake feed
    mock_parse.return_value = {
        'entries': [
            {
                'title': 'Test Article',
                'link': 'http://example.com/test-article',
                'published_parsed': (2023, 10, 1, 12, 0, 0, 0, 0, 0),
                'summary': 'This is a test summary.'
            }
        ],
        'feed': {'title': 'Test Source'}
    }

    # Call the function with a fake URL
    articles = get_all_rss_articles(['http://fakeurl.com/rss'])

    # Validate the returned list
    assert len(articles) == 1
    assert isinstance(articles[0], dict)
    assert 'title' in articles[0]
    assert 'url' in articles[0]
    assert 'source' in articles[0]
    assert 'published_at' in articles[0] 