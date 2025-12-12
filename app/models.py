from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship, declarative_base
from datetime import datetime

Base = declarative_base()

class Subreddit(Base):
    __tablename__ = "subreddits"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)
    is_active = Column(Boolean, default=True)

class ScannedPost(Base):
    __tablename__ = "scanned_posts"

    id = Column(Integer, primary_key=True, index=True)
    reddit_id = Column(String, unique=True, index=True)
    title = Column(String)
    url = Column(String)
    content = Column(Text) # The body of the post
    subreddit_id = Column(Integer, ForeignKey("subreddits.id"))
    scanned_at = Column(DateTime, default=datetime.utcnow)

    subreddit = relationship("Subreddit")
    generated_content = relationship("GeneratedContent", back_populates="post", uselist=False)

class GeneratedContent(Base):
    __tablename__ = "generated_content"

    id = Column(Integer, primary_key=True, index=True)
    post_id = Column(Integer, ForeignKey("scanned_posts.id"))
    linkedin_summary = Column(Text)
    newsletter_content = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)

    post = relationship("ScannedPost", back_populates="generated_content")
    publications = relationship("Publication", back_populates="content")

class Subscriber(Base):
    __tablename__ = "subscribers"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    is_active = Column(Boolean, default=True)

class Publication(Base):
    __tablename__ = "publications"

    id = Column(Integer, primary_key=True, index=True)
    content_id = Column(Integer, ForeignKey("generated_content.id"))
    platform = Column(String) # 'linkedin' or 'email'
    status = Column(String) # 'pending', 'sent', 'failed'
    sent_at = Column(DateTime, nullable=True)
    recipient_count = Column(Integer, default=0)

    content = relationship("GeneratedContent", back_populates="publications")
