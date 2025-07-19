import pytest
from unittest.mock import patch
from processing.summarizer import summarize_article
import asyncio
from processing.summarizer import summarize_batched

@patch('processing.summarizer.openai.ChatCompletion.create')
def test_summarize_article(mock_create):
    """
    Test summarize_article() to ensure it returns the expected summary text.
    """
    # Mock openai.ChatCompletion.create to return a fake summary
    mock_create.return_value = {
        'choices': [{'message': {'content': 'This is a test summary.'}}]
    }

    # Call the function with a test article
    summary = summarize_article('This is a test article.')

    # Validate the returned summary
    assert summary == 'This is a test summary.'

# If batched is used, add a test for summarize_batched
@patch('processing.summarizer.openai.ChatCompletion.create')
@pytest.mark.asyncio
async def test_summarize_batched(mock_create):
    """
    Test summarize_batched() to ensure it returns the expected summary text in batches.
    """
    # Mock openai.ChatCompletion.create to return a fake summary
    mock_create.return_value = {
        'choices': [{'message': {'content': 'This is a test summary.'}}]
    }

    # Call the function with a list of test articles
    summaries = await asyncio.gather(*[summarize_batched(a) for a in ['Article 1', 'Article 2']])

    # Validate the returned summaries
    assert summaries == ['This is a test summary.', 'This is a test summary.'] 