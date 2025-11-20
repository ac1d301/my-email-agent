"""API routes for prompt management."""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from app.db.database import get_db
from app.services.prompt_service import PromptService
from pydantic import BaseModel
from datetime import datetime

router = APIRouter(prefix="/api/prompts", tags=["prompts"])


class PromptResponse(BaseModel):
    """Prompt response model."""
    id: int
    prompt_type: str
    prompt_text: str
    updated_at: str
    
    class Config:
        from_attributes = True


class PromptUpdate(BaseModel):
    """Prompt update request."""
    prompt_text: str


@router.get("/", response_model=List[PromptResponse])
def get_all_prompts(db: Session = Depends(get_db)):
    """Get all prompts."""
    prompts = PromptService.get_all_prompts(db)
    return [PromptResponse(
        id=p.id,
        prompt_type=p.prompt_type,
        prompt_text=p.prompt_text,
        updated_at=p.updated_at.isoformat()
    ) for p in prompts]


@router.get("/{prompt_type}")
def get_prompt(prompt_type: str, db: Session = Depends(get_db)):
    """
    Get specific prompt by type.
    
    Valid types: categorization, action_item, auto_reply
    """
    prompt_text = PromptService.get_prompt(db, prompt_type)
    
    if not prompt_text:
        raise HTTPException(status_code=404, detail=f"Prompt type '{prompt_type}' not found")
    
    return {
        "prompt_type": prompt_type,
        "prompt_text": prompt_text
    }


@router.put("/{prompt_type}", response_model=PromptResponse)
def update_prompt(
    prompt_type: str,
    prompt_update: PromptUpdate,
    db: Session = Depends(get_db)
):
    """
    Update or create prompt.
    
    Valid types: categorization, action_item, auto_reply
    """
    valid_types = ["categorization", "action_item", "auto_reply"]
    
    if prompt_type not in valid_types:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid prompt type. Must be one of: {', '.join(valid_types)}"
        )
    
    prompt = PromptService.update_prompt(db, prompt_type, prompt_update.prompt_text)
    
    return PromptResponse(
        id=prompt.id,
        prompt_type=prompt.prompt_type,
        prompt_text=prompt.prompt_text,
        updated_at=prompt.updated_at.isoformat()
    )
