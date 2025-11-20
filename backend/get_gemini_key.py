"""Helper script to test Gemini API key."""
import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

print("=" * 60)
print("🔑 GEMINI API KEY STATUS")
print("=" * 60)

if not GEMINI_API_KEY:
    print("\n❌ No GEMINI_API_KEY found in .env file")
    print("\n📝 To fix this:")
    print("1. Get a FREE API key from: https://ai.google.dev/")
    print("2. Click 'Get API Key' button")
    print("3. Create a new API key")
    print("4. Copy the key")
    print("5. Add to backend/.env:")
    print("   GEMINI_API_KEY=your_actual_key_here")
    print("\n")
elif GEMINI_API_KEY == "your_gemini_api_key_here":
    print("\n⚠️  GEMINI_API_KEY is set to placeholder value")
    print("   Current value: 'your_gemini_api_key_here'")
    print("\n📝 To fix this:")
    print("1. Get a FREE API key from: https://ai.google.dev/")
    print("2. Replace the placeholder in backend/.env")
    print("\n")
else:
    # Test the API key
    print(f"\n✅ GEMINI_API_KEY is configured")
    print(f"   Length: {len(GEMINI_API_KEY)} characters")
    print(f"   Preview: {GEMINI_API_KEY[:10]}...{GEMINI_API_KEY[-10:]}")
    
    # Try to initialize
    try:
        import google.generativeai as genai
        genai.configure(api_key=GEMINI_API_KEY)
        model = genai.GenerativeModel('gemini-pro')
        
        # Test with simple prompt
        print("\n🧪 Testing API key with simple request...")
        response = model.generate_content("Say 'Hello, I am working!'")
        print(f"✅ API Key is VALID!")
        print(f"   Response: {response.text[:100]}")
        
    except Exception as e:
        print(f"\n❌ API Key test FAILED: {e}")
        print("\n   This could mean:")
        print("   - API key is invalid")
        print("   - API key doesn't have required permissions")
        print("   - Network/firewall issue")
        print("\n   Try generating a new key from: https://ai.google.dev/")

print("=" * 60)
