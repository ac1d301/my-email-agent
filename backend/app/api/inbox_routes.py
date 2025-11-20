"""API routes for inbox management."""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from app.db.database import get_db
from app.services.email_service import EmailService
from pydantic import BaseModel

router = APIRouter(prefix="/api/inbox", tags=["inbox"])


class EmailResponse(BaseModel):
    """Email response model."""
    id: int
    sender: str
    subject: str
    body: str
    timestamp: str
    category: Optional[str]
    action_items: Optional[list]
    is_processed: bool
    
    class Config:
        from_attributes = True


class ProcessResponse(BaseModel):
    """Processing result response."""
    email_id: int
    category: Optional[str]
    action_items: list
    draft_id: Optional[int]


@router.get("/", response_model=List[EmailResponse])
def get_inbox(
    category: Optional[str] = None,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """
    Get all emails with optional filtering.
    
    Query params:
        - category: Filter by category (Important, Newsletter, Spam, To-Do)
        - limit: Max emails to return (default 100)
    """
    emails = EmailService.get_all_emails(db, category=category, limit=limit)
    return [EmailResponse(
        id=e.id,
        sender=e.sender,
        subject=e.subject,
        body=e.body,
        timestamp=e.timestamp.isoformat(),
        category=e.category,
        action_items=e.action_items,
        is_processed=e.is_processed
    ) for e in emails]


@router.get("/{email_id}", response_model=EmailResponse)
def get_email(email_id: int, db: Session = Depends(get_db)):
    """Get single email by ID."""
    email = EmailService.get_email_by_id(db, email_id)
    
    if not email:
        raise HTTPException(status_code=404, detail="Email not found")
    
    return EmailResponse(
        id=email.id,
        sender=email.sender,
        subject=email.subject,
        body=email.body,
        timestamp=email.timestamp.isoformat(),
        category=email.category,
        action_items=email.action_items,
        is_processed=email.is_processed
    )


@router.post("/process/{email_id}", response_model=ProcessResponse)
def process_email(email_id: int, db: Session = Depends(get_db)):
    """Process specific email through LLM pipeline."""
    email = EmailService.get_email_by_id(db, email_id)
    
    if not email:
        raise HTTPException(status_code=404, detail="Email not found")
    
    result = EmailService.process_email(db, email)
    return ProcessResponse(**result)


@router.post("/process-all")
def process_all_emails(db: Session = Depends(get_db)):
    """Process all unprocessed emails."""
    results = EmailService.process_all_emails(db)
    return {
        "processed_count": len(results),
        "results": results
    }
