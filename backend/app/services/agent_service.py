"""Agent service for conversational email interactions."""
from sqlalchemy.orm import Session
from app.models.email import Email
from app.services.llm_service import llm_service
from app.services.email_service import EmailService
from typing import Dict, Any, Optional


class AgentService:
    """Service for email agent chat functionality."""
    
    @staticmethod
    def chat(db: Session, user_query: str, email_id: Optional[int] = None) -> Dict[str, Any]:
        """
        Process user chat query about emails.
        
        Args:
            db: Database session
            user_query: User's question or command
            email_id: Optional specific email to discuss
            
        Returns:
            Dict with response and metadata
        """
        if not llm_service.is_available():
            return {
                "response": "LLM service is not available. Please configure your OpenAI API key.",
                "error": True
            }
        
        # Build context
        context = AgentService._build_context(db, user_query, email_id)
        
        # Get LLM response
        response_text = llm_service.chat(user_query, context)
        
        return {
            "response": response_text,
            "error": False,
            "context_emails": email_id if email_id else "all"
        }
    
    @staticmethod
    def _build_context(db: Session, user_query: str, email_id: Optional[int] = None) -> str:
        """
        Build context for agent based on query.
        
        Args:
            db: Database session
            user_query: User's query
            email_id: Optional specific email
            
        Returns:
            Context string for LLM
        """
        context_parts = []
        
        # If specific email requested
        if email_id:
            email = EmailService.get_email_by_id(db, email_id)
            if email:
                context_parts.append(f"Email #{email.id}:")
                context_parts.append(f"From: {email.sender}")
                context_parts.append(f"Subject: {email.subject}")
                context_parts.append(f"Body: {email.body[:500]}...")
                context_parts.append(f"Category: {email.category or 'Not categorized'}")
                
                if email.action_items:
                    context_parts.append(f"Action Items: {email.action_items}")
        
        # Otherwise, provide inbox summary
        else:
            # Check for keywords to filter emails
            query_lower = user_query.lower()
            
            if "urgent" in query_lower or "important" in query_lower:
                emails = EmailService.get_all_emails(db, category="Important", limit=10)
                context_parts.append(f"Important Emails ({len(emails)}):")
            elif "todo" in query_lower or "to-do" in query_lower or "task" in query_lower:
                emails = EmailService.get_all_emails(db, category="To-Do", limit=10)
                context_parts.append(f"To-Do Emails ({len(emails)}):")
            elif "newsletter" in query_lower:
                emails = EmailService.get_all_emails(db, category="Newsletter", limit=10)
                context_parts.append(f"Newsletters ({len(emails)}):")
            else:
                emails = EmailService.get_all_emails(db, limit=20)
                context_parts.append(f"Recent Emails ({len(emails)}):")
            
            # Add email summaries
            for email in emails[:10]:  # Limit to 10 for context window
                context_parts.append(
                    f"- [{email.category or 'N/A'}] From {email.sender}: {email.subject}"
                )
        
        return "\n".join(context_parts)
    
    @staticmethod
    def process_email_with_agent(db: Session, email_id: int) -> Dict[str, Any]:
        """
        Process specific email and return insights.
        
        Args:
            db: Database session
            email_id: Email to process
            
        Returns:
            Processing results
        """
        email = EmailService.get_email_by_id(db, email_id)
        
        if not email:
            return {"error": "Email not found"}
        
        # Process email
        results = EmailService.process_email(db, email)
        
        # Generate summary using agent
        summary_query = f"Summarize this email and highlight key points."
        summary_response = AgentService.chat(db, summary_query, email_id=email_id)
        
        return {
            **results,
            "summary": summary_response["response"]
        }

