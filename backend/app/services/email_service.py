"""Email processing service with LLM pipelines."""
from sqlalchemy.orm import Session
from app.models.email import Email
from app.models.draft import Draft
from app.services.llm_service import llm_service
from app.services.prompt_service import PromptService
from typing import Optional, List


class EmailService:
    """Service for email processing and management."""
    
    @staticmethod
    def get_all_emails(db: Session, category: Optional[str] = None, limit: int = 100) -> List[Email]:
        """
        Get all emails with optional filtering.
        
        Args:
            db: Database session
            category: Optional category filter
            limit: Max emails to return
            
        Returns:
            List of Email objects
        """
        query = db.query(Email)
        
        if category:
            query = query.filter(Email.category == category)
        
        return query.order_by(Email.timestamp.desc()).limit(limit).all()
    
    @staticmethod
    def get_email_by_id(db: Session, email_id: int) -> Optional[Email]:
        """Get single email by ID."""
        return db.query(Email).filter(Email.id == email_id).first()
    
    @staticmethod
    def categorize_email(db: Session, email: Email) -> Optional[str]:
        """
        Categorize email using LLM.
        
        Args:
            db: Database session
            email: Email object to categorize
            
        Returns:
            Category string or None
        """
        if not llm_service.is_available():
            print("⚠️  LLM not available, skipping categorization")
            return "Uncategorized"
        
        # Get categorization prompt
        prompt = PromptService.get_prompt(db, "categorization")
        
        # Build email content
        email_content = f"Subject: {email.subject}\n\nBody:\n{email.body}"
        
        # Call LLM
        category = llm_service.categorize_email(email_content, prompt)
        
        if category:
            email.category = category
            db.commit()
            print(f"✅ Categorized email {email.id} as: {category}")
        
        return category
    
    @staticmethod
    def extract_action_items(db: Session, email: Email) -> Optional[List[dict]]:
        """
        Extract action items from email using LLM.
        
        Args:
            db: Database session
            email: Email object
            
        Returns:
            List of action item dicts or None
        """
        if not llm_service.is_available():
            print("⚠️  LLM not available, skipping action item extraction")
            return []
        
        # Get action item prompt
        prompt = PromptService.get_prompt(db, "action_item")
        
        # Build email content
        email_content = f"Subject: {email.subject}\n\nBody:\n{email.body}"
        
        # Call LLM
        action_items = llm_service.extract_action_items(email_content, prompt)
        
        if action_items:
            email.action_items = action_items
            db.commit()
            print(f"✅ Extracted {len(action_items)} action items from email {email.id}")
        
        return action_items
    
    @staticmethod
    def generate_reply_draft(db: Session, email: Email) -> Optional[Draft]:
        """
        Generate auto-reply draft for email.
        
        Args:
            db: Database session
            email: Email to reply to
            
        Returns:
            Draft object or None
        """
        if not llm_service.is_available():
            print("⚠️  LLM not available, skipping draft generation")
            return None
        
        # Get auto-reply prompt
        prompt = PromptService.get_prompt(db, "auto_reply")
        
        # Build email content
        email_content = f"Subject: {email.subject}\n\nBody:\n{email.body}"
        
        # Call LLM
        reply_data = llm_service.generate_reply(email_content, prompt)
        
        if reply_data and "subject" in reply_data and "body" in reply_data:
            # Create draft
            draft = Draft(
                email_id=email.id,
                subject=reply_data["subject"],
                body=reply_data["body"],
                metadata={"source": "auto_reply", "original_subject": email.subject}
            )
            db.add(draft)
            db.commit()
            db.refresh(draft)
            print(f"✅ Generated reply draft for email {email.id}")
            return draft
        
        return None
    
    @staticmethod
    def process_email(db: Session, email: Email) -> dict:
        """
        Run full processing pipeline on email.
        
        Args:
            db: Database session
            email: Email to process
            
        Returns:
            Dict with processing results
        """
        results = {
            "email_id": email.id,
            "category": None,
            "action_items": [],
            "draft_id": None
        }
        
        # Categorize
        category = EmailService.categorize_email(db, email)
        results["category"] = category
        
        # Extract action items
        action_items = EmailService.extract_action_items(db, email)
        results["action_items"] = action_items or []
        
        # Generate draft if appropriate (e.g., for To-Do items)
        if category in ["To-Do", "Important"]:
            draft = EmailService.generate_reply_draft(db, email)
            if draft:
                results["draft_id"] = draft.id
        
        # Mark as processed
        email.is_processed = True
        db.commit()
        
        print(f"✅ Fully processed email {email.id}")
        return results
    
    @staticmethod
    def process_all_emails(db: Session) -> list:
        """Process all unprocessed emails."""
        unprocessed = db.query(Email).filter(Email.is_processed == False).all()
        results = []
        
        for email in unprocessed:
            result = EmailService.process_email(db, email)
            results.append(result)
        
        print(f"✅ Processed {len(results)} emails")
        return results
