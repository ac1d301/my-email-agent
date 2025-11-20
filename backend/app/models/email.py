"""Email model for storing inbox emails."""
from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, JSON
from datetime import datetime
from app.db.database import Base


class Email(Base):
    """
    Email model representing inbox emails.
    
    Attributes:
        id: Primary key
        sender: Email sender address
        subject: Email subject line
        body: Email body content
        timestamp: When email was received
        category: Computed category (Important, Newsletter, Spam, To-Do)
        action_items: Extracted tasks as JSON array
        is_processed: Whether email has been processed by LLM
    """
    __tablename__ = "emails"
    
    id = Column(Integer, primary_key=True, index=True)
    sender = Column(String(255), nullable=False, index=True)
    subject = Column(String(500), nullable=False)
    body = Column(Text, nullable=False)
    timestamp = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)
    
    # LLM-computed fields
    category = Column(String(50), nullable=True, index=True)  # Important, Newsletter, Spam, To-Do
    action_items = Column(JSON, nullable=True)  # List of extracted tasks
    is_processed = Column(Boolean, default=False, nullable=False)
    
    def __repr__(self):
        return f"<Email(id={self.id}, subject='{self.subject[:30]}...', category={self.category})>"
