import openai
import logging
from config.config import OPENAI_API_KEY

# Function for article summarization
def summarize_article(article_text: str) -> str:
    """
    Summarize the given article text using OpenAI's GPT-4.

    Args:
        article_text (str): The full text of the article to summarize.

    Returns:
        str: A natural-language summary of the article.
    """
    if not article_text.strip():  # Fallback for empty input
        return ""

    try:
        client = openai.OpenAI(api_key=OPENAI_API_KEY)
        response = client.chat.completions.create(
            model="gpt-4",
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": f"Summarize this article in 3–5 sentences: {article_text}"}
            ],
            max_tokens=300,
            temperature=0.5
        )
        summary = response.choices[0].message.content.strip()
        return summary if len(summary) < 500 else summary[:500]
    except Exception as e:
        logging.error(f"Error summarizing article: {e}")
        return "Error: Unable to summarize the article at this time."

# Sample usage for testing
# summaries = await asyncio.gather(*[summarize_batched(a) for a in articles])

# Testing is advised to ensure the function handles various input cases, including empty strings and short articles. 