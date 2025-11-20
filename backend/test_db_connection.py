"""Test database connection."""
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

print(f"DATABASE_URL configured: {bool(DATABASE_URL)}")
if DATABASE_URL:
    # Hide password for security
    if "@" in DATABASE_URL:
        parts = DATABASE_URL.split("@")
        masked_url = parts[0].split(":")[0] + ":***@" + parts[1]
        print(f"DATABASE_URL format: {masked_url}")
    else:
        print("DATABASE_URL format seems incorrect (no @ symbol found)")
else:
    print("❌ DATABASE_URL is not set in .env file")
    print("\nPlease configure your DATABASE_URL in backend/.env")
    print("Example format:")
    print("DATABASE_URL=postgresql://postgres:YOUR_PASSWORD@db.YOUR_PROJECT_REF.supabase.co:5432/postgres")
