"""
Simple script to test OpenAI API key
"""
import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
load_dotenv()

# Get API key
api_key = os.getenv("OPENAI_API_KEY")

if not api_key or api_key == "your_openai_api_key_here":
    print("❌ ERROR: OPENAI_API_KEY not set in .env file")
    exit(1)

print("✓ API key found in .env file")
print(f"✓ API key starts with: {api_key[:8]}...")

# Test API connection
try:
    client = OpenAI(api_key=api_key)
    print("\n✓ OpenAI client initialized")

    # Make a simple test call
    print("✓ Testing API connection with a simple request...")
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": "Say 'API test successful' in exactly 3 words."}
        ],
        max_tokens=10
    )

    result = response.choices[0].message.content
    print(f"✓ API Response: {result}")
    print("\n✅ SUCCESS! OpenAI API key is valid and working!")

except Exception as e:
    print(f"\n❌ ERROR: Failed to connect to OpenAI API")
    print(f"Error details: {str(e)}")
    exit(1)
