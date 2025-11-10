"""
Simple test script to verify the career agent works correctly.
Run this before deployment to ensure everything is configured properly.
"""

from src.agent import CareerAgent


def test_agent():
    """Test the career agent with sample questions."""
    print("=" * 60)
    print("Career Chatbot - Test Script")
    print("=" * 60)
    print()

    try:
        # Initialize agent
        print("1. Initializing agent...")
        agent = CareerAgent()
        print("   ✓ Agent initialized successfully")
        print()

        # Test questions
        test_questions = [
            "What's Doruk's background?",
            "What are his main skills?",
        ]

        for i, question in enumerate(test_questions, 1):
            print(f"2.{i}. Testing question: '{question}'")
            response = agent.chat(question)
            print(f"   Response: {response[:150]}...")
            print(f"   ✓ Question answered successfully")
            print()

        print("=" * 60)
        print("All tests passed! ✓")
        print("=" * 60)
        print()
        print("Your chatbot is ready to deploy!")
        print("Run: python app.py")

    except Exception as e:
        print(f"❌ Error: {e}")
        print()
        print("Please check:")
        print("- Is your .env file configured with OPENAI_API_KEY?")
        print("- Are your documents in the files_database/ folder?")
        print("- Did you install all requirements? (pip install -r requirements.txt)")


if __name__ == "__main__":
    test_agent()
