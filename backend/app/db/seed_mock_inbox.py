"""Seed database with mock emails from JSON file."""
import json
import os
from datetime import datetime
from app.db.database import SessionLocal, init_db
from app.models.email import Email


def load_mock_emails():
    """Load mock emails from JSON and populate database."""
    print("📧 Loading mock inbox...")
    
    # Initialize database first
    init_db()
    
    # Find emails.json file
    possible_paths = [
        "mock_inbox/emails.json",
        "../mock_inbox/emails.json",
        "../../mock_inbox/emails.json",
    ]
    
    emails_file = None
    for path in possible_paths:
        if os.path.exists(path):
            emails_file = path
            break
    
    if not emails_file:
        print("❌ Could not find emails.json file")
        return
    
    # Load JSON data
    with open(emails_file, 'r', encoding='utf-8') as f:
        emails_data = json.load(f)
    
    # Create database session
    db = SessionLocal()
    
    try:
        # Check if emails already exist
        existing_count = db.query(Email).count()
        if existing_count > 0:
            print(f"⚠️  Database already contains {existing_count} emails.")
            response = input("Do you want to clear and reload? (yes/no): ")
            if response.lower() != 'yes':
                print("Aborting seed.")
                return
            else:
                # Clear existing emails
                db.query(Email).delete()
                db.commit()
                print("✅ Cleared existing emails")
        
        # Add mock emails
        for email_data in emails_data:
            email = Email(
                sender=email_data['sender'],
                subject=email_data['subject'],
                body=email_data['body'],
                timestamp=datetime.fromisoformat(email_data['timestamp']),
                is_processed=False
            )
            db.add(email)
        
        db.commit()
        print(f"✅ Successfully loaded {len(emails_data)} mock emails into database!")
        
    except Exception as e:
        print(f"❌ Error loading emails: {e}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    load_mock_emails()
