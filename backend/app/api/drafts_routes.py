"""API routes for draft management."""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from app.db.database import get_db
from app.models.draft import Draft
from pydantic import BaseModel

router = APIRouter(prefix="/api/drafts", tags=["drafts"])


class DraftResponse(BaseModel):
    """Draft response model."""
    id: int
    email_id: Optional[int]
    subject: str
    body: str
    created_at: str
    metadata: Optional[dict]
    
    class Config:
        from_attributes = True


class DraftCreate(BaseModel):
    """Draft creation request."""
    email_id: Optional[int] = None
    subject: str
    body: str
    metadata: Optional[dict] = None


class DraftUpdate(BaseModel):
    """Draft update request."""
    subject: Optional[str] = None
    body: Optional[str] = None
    metadata: Optional[dict] = None


@router.get("/", response_model=List[DraftResponse])
def get_all_drafts(
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """Get all drafts."""
    drafts = db.query(Draft).order_by(Draft.created_at.desc()).limit(limit).all()
    return [DraftResponse(
        id=d.id,
        email_id=d.email_id,
        subject=d.subject,
        body=d.body,
        created_at=d.created_at.isoformat(),
        metadata=d.metadata
    ) for d in drafts]


@router.get("/{draft_id}", response_model=DraftResponse)
def get_draft(draft_id: int, db: Session = Depends(get_db)):
    """Get single draft by ID."""
    draft = db.query(Draft).filter(Draft.id == draft_id).first()
    
    if not draft:
        raise HTTPException(status_code=404, detail="Draft not found")
    
    return DraftResponse(
        id=draft.id,
        email_id=draft.email_id,
        subject=draft.subject,
        body=draft.body,
        created_at=draft.created_at.isoformat(),
        metadata=draft.metadata
    )


@router.post("/", response_model=DraftResponse)
def create_draft(
    draft_data: DraftCreate,
    db: Session = Depends(get_db)
):
    """Create new draft."""
    draft = Draft(
        email_id=draft_data.email_id,
        subject=draft_data.subject,
        body=draft_data.body,
        metadata=draft_data.metadata
    )
    
    db.add(draft)
    db.commit()
    db.refresh(draft)
    
    return DraftResponse(
        id=draft.id,
        email_id=draft.email_id,
        subject=draft.subject,
        body=draft.body,
        created_at=draft.created_at.isoformat(),
        metadata=draft.metadata
    )


@router.put("/{draft_id}", response_model=DraftResponse)
def update_draft(
    draft_id: int,
    draft_update: DraftUpdate,
    db: Session = Depends(get_db)
):
    """Update existing draft."""
    draft = db.query(Draft).filter(Draft.id == draft_id).first()
    
    if not draft:
        raise HTTPException(status_code=404, detail="Draft not found")
    
    if draft_update.subject is not None:
        draft.subject = draft_update.subject
    if draft_update.body is not None:
        draft.body = draft_update.body
    if draft_update.metadata is not None:
        draft.metadata = draft_update.metadata
    
    db.commit()
    db.refresh(draft)
    
    return DraftResponse(
        id=draft.id,
        email_id=draft.email_id,
        subject=draft.subject,
        body=draft.body,
        created_at=draft.created_at.isoformat(),
        metadata=draft.metadata
    )


@router.delete("/{draft_id}")
def delete_draft(draft_id: int, db: Session = Depends(get_db)):
    """Delete draft."""
    draft = db.query(Draft).filter(Draft.id == draft_id).first()
    
    if not draft:
        raise HTTPException(status_code=404, detail="Draft not found")
    
    db.delete(draft)
    db.commit()
    
    return {"message": f"Draft {draft_id} deleted successfully"}
