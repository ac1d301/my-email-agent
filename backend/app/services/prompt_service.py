"""Prompt management service."""
import os
from sqlalchemy.orm import Session
from app.models.prompts import Prompt
from app.utils.default_prompts import CATEGORIZATION_PROMPT, ACTION_ITEM_PROMPT, AUTO_REPLY_PROMPT


class PromptService:
    """Service for managing user-configurable prompts."""
    
    @staticmethod
    def get_prompt(db: Session, prompt_type: str) -> str:
        """
        Get prompt by type.
        
        Args:
            db: Database session
            prompt_type: Type of prompt (categorization, action_item, auto_reply)
            
        Returns:
            Prompt text
        """
        prompt = db.query(Prompt).filter(Prompt.prompt_type == prompt_type).first()
        
        if prompt:
            return prompt.prompt_text
        
        # Return default if not found
        return PromptService._get_default_prompt(prompt_type)
    
    @staticmethod
    def _get_default_prompt(prompt_type: str) -> str:
        """Get default prompt from constants."""
        defaults = {
            "categorization": CATEGORIZATION_PROMPT,
            "action_item": ACTION_ITEM_PROMPT,
            "auto_reply": AUTO_REPLY_PROMPT
        }
        return defaults.get(prompt_type, "")
    
    @staticmethod
    def _load_prompt_from_file(prompt_type: str) -> str:
        """Load prompt from file in /prompts directory."""
        file_map = {
            "categorization": "categorization_prompt.txt",
            "action_item": "action_item_prompt.txt",
            "auto_reply": "auto_reply_prompt.txt"
        }
        
        filename = file_map.get(prompt_type)
        if not filename:
            return ""
        
        # Try multiple possible paths
        possible_paths = [
            os.path.join("prompts", filename),
            os.path.join("..", "prompts", filename),
            os.path.join("..", "..", "prompts", filename),
        ]
        
        for path in possible_paths:
            try:
                if os.path.exists(path):
                    with open(path, 'r', encoding='utf-8') as f:
                        return f.read().strip()
            except Exception as e:
                print(f"⚠️  Could not read {path}: {e}")
        
        return ""
    
    @staticmethod
    def update_prompt(db: Session, prompt_type: str, new_text: str) -> Prompt:
        """
        Update or create prompt.
        
        Args:
            db: Database session
            prompt_type: Type of prompt
            new_text: New prompt text
            
        Returns:
            Updated Prompt object
        """
        prompt = db.query(Prompt).filter(Prompt.prompt_type == prompt_type).first()
        
        if prompt:
            prompt.prompt_text = new_text
        else:
            prompt = Prompt(prompt_type=prompt_type, prompt_text=new_text)
            db.add(prompt)
        
        db.commit()
        db.refresh(prompt)
        return prompt
    
    @staticmethod
    def get_all_prompts(db: Session) -> list:
        """Get all prompts."""
        return db.query(Prompt).all()
    
    @staticmethod
    def initialize_default_prompts(db: Session) -> None:
        """
        Initialize database with default prompts.
        Loads from files if available, otherwise uses constants.
        """
        prompt_types = ["categorization", "action_item", "auto_reply"]
        
        for prompt_type in prompt_types:
            existing = db.query(Prompt).filter(Prompt.prompt_type == prompt_type).first()
            
            if not existing:
                # Try to load from file first
                prompt_text = PromptService._load_prompt_from_file(prompt_type)
                
                # Fall back to default constants
                if not prompt_text:
                    prompt_text = PromptService._get_default_prompt(prompt_type)
                
                if prompt_text:
                    prompt = Prompt(prompt_type=prompt_type, prompt_text=prompt_text)
                    db.add(prompt)
                    print(f"✅ Initialized {prompt_type} prompt")
        
        db.commit()
        print("✅ All default prompts initialized!")
