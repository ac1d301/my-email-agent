"""Script to update .env file with Gemini API key from clipboard."""
import os
import re

# Try to get API key from environment first (if already set)
current_key = os.getenv("GEMINI_API_KEY")

print("=" * 70)
print("🔑 GEMINI API KEY SETUP")
print("=" * 70)
print()

# For Windows, try to get from clipboard
try:
    import pyperclip
    clipboard_content = pyperclip.paste()
    
    # Check if clipboard contains something that looks like an API key
    # Gemini API keys typically start with "AIza"
    if clipboard_content and (clipboard_content.startswith("AIza") or len(clipboard_content) > 30):
        print(f"✅ Found API key in clipboard!")
        print(f"   Length: {len(clipboard_content)} characters")
        print(f"   Preview: {clipboard_content[:15]}...{clipboard_content[-10:]}")
        print()
        
        api_key = clipboard_content.strip()
        
        # Read current .env file
        env_path = ".env"
        if os.path.exists(env_path):
            with open(env_path, 'r') as f:
                env_content = f.read()
            
            # Check if GEMINI_API_KEY already exists
            if "GEMINI_API_KEY=" in env_content:
                # Replace existing key
                env_content = re.sub(
                    r'GEMINI_API_KEY=.*',
                    f'GEMINI_API_KEY={api_key}',
                    env_content
                )
                print("♻️  Updating existing GEMINI_API_KEY in .env file...")
            else:
                # Add new key
                env_content += f"\nGEMINI_API_KEY={api_key}\n"
                print("➕ Adding GEMINI_API_KEY to .env file...")
            
            # Write back to .env
            with open(env_path, 'w') as f:
                f.write(env_content)
            
            print("✅ .env file updated successfully!")
            print()
            print("🔄 The backend server should auto-reload now.")
            print("   Watch for: '✅ LLM Service initialized with Google Gemini API'")
            print()
        else:
            print(f"❌ .env file not found at: {env_path}")
            print("   Creating new .env file...")
            with open(env_path, 'w') as f:
                f.write(f"GEMINI_API_KEY={api_key}\n")
            print("✅ Created .env file with API key!")
    else:
        print("⚠️  No API key found in clipboard")
        print(f"   Clipboard content: {clipboard_content[:50] if clipboard_content else 'empty'}")
        print()
        print("📋 To set up manually:")
        print("   1. Copy your Gemini API key")
        print("   2. Edit backend/.env file")
        print("   3. Add: GEMINI_API_KEY=your_actual_key_here")

except ImportError:
    print("⚠️  pyperclip not installed (needed for clipboard access)")
    print()
    print("📝 Manual setup:")
    print("   1. Your API key has been copied to clipboard")
    print("   2. Open: backend/.env")
    print("   3. Find or add: GEMINI_API_KEY=")
    print("   4. Paste your API key after the =")
    print()
    print("   Or install pyperclip: pip install pyperclip")
    
except Exception as e:
    print(f"❌ Error: {e}")
    print()
    print("📝 Manual setup instructions:")
    print("   1. Open: backend/.env")
    print("   2. Add this line:")
    print("   GEMINI_API_KEY=your_api_key_from_google_ai_studio")

print("=" * 70)
