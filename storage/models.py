from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime, Boolean
from sqlalchemy.ext.declarative import declarative_base

# Define the declarative base
Base = declarative_base()

# Define the NewsItem model
class NewsItem(Base):
    __tablename__ = 'news_items'

    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    source = Column(String, nullable=False)
    url = Column(String, unique=True, nullable=False)
    content = Column(Text, nullable=False)
    summary = Column(Text)
    tags = Column(String)
    published_at = Column(DateTime)
    is_published = Column(Boolean, default=False)

# Testing is advised to ensure the model fields are correctly populated and unique constraints are enforced. 