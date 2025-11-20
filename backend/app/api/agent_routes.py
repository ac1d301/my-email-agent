"""API routes for agent chat functionality."""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import Optional
from app.db.database import get_db
from app.services.agent_service import AgentService
from pydantic import BaseModel

router = APIRouter(prefix="/api/agent", tags=["agent"])


class ChatRequest(BaseModel):
    """Chat request model."""
    query: str
    email_id: Optional[int] = None


class ChatResponse(BaseModel):
    """Chat response model."""
    response: str
    error: bool
    context_emails: str


@router.post("/chat", response_model=ChatResponse)
def chat_with_agent(
    chat_request: ChatRequest,
    db: Session = Depends(get_db)
):
    """
    Chat with email agent.
    
    Send queries like:
        - "Summarize urgent emails"
        - "What tasks do I have?"
        - "Show me important emails from today"
    
    Optionally specify email_id to focus on a specific email.
    """
    result = AgentService.chat(
        db,
        user_query=chat_request.query,
        email_id=chat_request.email_id
    )
    
    return ChatResponse(**result)


@router.post("/process-email/{email_id}")
def process_email_with_insights(email_id: int, db: Session = Depends(get_db)):
    """
    Process email and get AI-generated insights.
    
    Returns categorization, action items, draft, and summary.
    """
    result = AgentService.process_email_with_agent(db, email_id)
    
    if "error" in result:
        raise HTTPException(status_code=404, detail=result["error"])
    
    return result
