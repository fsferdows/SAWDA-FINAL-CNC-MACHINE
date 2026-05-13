from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from backend.database import Base
from datetime import datetime

class SocialAccount(Base):
    __tablename__ = "social_accounts"

    id = Column(Integer, primary_key=True, index=True)
    platform = Column(String, index=True) # e.g. 'twitter', 'facebook'
    account_name = Column(String)
    access_token = Column(String, nullable=True)
    refresh_token = Column(String, nullable=True)

class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True, index=True)
    content = Column(Text)
    scheduled_time = Column(DateTime)
    platform = Column(String)
    status = Column(String, default="pending") # pending, posted, failed
    created_at = Column(DateTime, default=datetime.utcnow)
