"""Prompt model for storing user-configurable LLM prompts."""
from sqlalchemy import Column, Integer, String, Text, DateTime
from datetime import datetime
from app.db.database import Base


class Prompt(Base):
    """
    Prompt model for storing configurable LLM prompts.
    
    Attributes:
        id: Primary key
        prompt_type: Type of prompt (categorization, action_item, auto_reply)
        prompt_text: The actual prompt template text
        updated_at: Last update timestamp
    """
    __tablename__ = "prompts"
    
    id = Column(Integer, primary_key=True, index=True)
    prompt_type = Column(String(50), unique=True, nullable=False, index=True)
    prompt_text = Column(Text, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    
    def __repr__(self):
        return f"<Prompt(type='{self.prompt_type}', updated={self.updated_at})>"
