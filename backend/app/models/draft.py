"""Draft model for storing email drafts."""
from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, JSON
from datetime import datetime
from app.db.database import Base


class Draft(Base):
    """
    Draft model for storing generated email drafts.
    
    Attributes:
        id: Primary key
        email_id: Foreign key to source email (nullable for new emails)
        subject: Draft subject line
        body: Draft body content
        created_at: When draft was created
        draft_metadata: Additional info as JSON (tone, context, etc.)
    """
    __tablename__ = "drafts"
    
    id = Column(Integer, primary_key=True, index=True)
    email_id = Column(Integer, ForeignKey("emails.id"), nullable=True)  # Null for new emails
    subject = Column(String(500), nullable=False)
    body = Column(Text, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False, index=True)
    draft_metadata = Column(JSON, nullable=True)  # Store tone, context, etc.
    
    def __repr__(self):
        return f"<Draft(id={self.id}, subject='{self.subject[:30]}...', email_id={self.email_id})>"
