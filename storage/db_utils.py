from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.exc import IntegrityError
import logging
from config.config import DATABASE_URL
from storage.models import Base, NewsItem

# Create an engine
engine = create_engine(DATABASE_URL)

# Create a configured "SessionLocal" class
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Function to initialize the database
def init_db():
    """
    Create all tables in the database.
    """
    Base.metadata.create_all(bind=engine)

# Function to get a new session
def get_session():
    """
    Return a new session instance.

    Returns:
        Session: A new SQLAlchemy session.
    """
    return SessionLocal()

# Function to save a news item
def save_news_item(item: dict) -> bool:
    """
    Insert a new news item or skip if duplicate by URL.

    Args:
        item (dict): A dictionary containing news item data.

    Returns:
        bool: True if the item was saved, False if it was a duplicate.
    """
    session = get_session()
    try:
        # Check if the news item already exists
        exists = session.query(NewsItem).filter_by(url=item.get('url')).first()
        if exists:
            logging.warning(f"⚠️ Duplicate: {item.get('title')}")
            return False
        news_item = NewsItem(
            title=item.get('title'),
            source=item.get('source'),
            url=item.get('url'),
            content=item.get('content'),
            summary=item.get('summary'),
            tags=item.get('tags'),
            published_at=item.get('published_at'),
            is_published=item.get('is_published', False)
        )
        session.add(news_item)
        session.commit()
        logging.info(f"✅ Saved: {item.get('title')}")
        return True
    except IntegrityError:
        session.rollback()
        logging.warning(f"⚠️ Duplicate: {item.get('title')}")
        return False
    except Exception as e:
        session.rollback()
        logging.error(f"❌ Error saving item: {e}")
        return False
    finally:
        session.close()

# Testing is advised to ensure the database functions correctly handle session management and uniqueness constraints. 