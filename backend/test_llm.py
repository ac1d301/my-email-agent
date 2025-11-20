"""Test LLM service with email processing."""
from app.db.database import SessionLocal
from app.models.email import Email
from app.services.llm_service import llm_service
from app.services.prompt_service import PromptService

# Initialize database
db = SessionLocal()

# Get first email
email = db.query(Email).first()
print(f"Testing with email ID: {email.id}")
print(f"Subject: {email.subject}")
print()

# Get prompt
prompt = PromptService.get_prompt(db, "categorization")
print(f"Prompt: {prompt[:100]}...")
print()

# Build email content
email_content = f"Subject: {email.subject}\n\nBody:\n{email.body}"
print(f"Email content length: {len(email_content)} chars")
print()

# Test LLM
print("🧪 Testing LLM categorization...")
category = llm_service.categorize_email(email_content, prompt)
print(f"Category result: {category}")
print(f"Type: {type(category)}")

db.close()
