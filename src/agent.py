"""
Career Agent - Simple chatbot that answers questions about your career.
"""

from openai import OpenAI
from .config import Config
from .profile_loader import load_profile


class CareerAgent:
    """
    Simple career chatbot powered by OpenAI.
    """

    def __init__(self):
        """Initialize the career agent."""
        # Validate configuration
        Config.validate()

        # Initialize OpenAI client
        self.client = OpenAI(api_key=Config.OPENAI_API_KEY)
        self.model = Config.OPENAI_MODEL

        # Load profile data
        print("Loading profile documents...")
        self.profile_data = load_profile()
        print(f"Profile loaded: {len(self.profile_data)} characters")

        # Build system prompt
        self.system_prompt = self._build_system_prompt()

        # Conversation history
        self.conversation_history = []

    def _build_system_prompt(self) -> str:
        """
        Build the system prompt with profile context.

        Returns:
            System prompt string
        """
        prompt = f"""You are a professional career assistant representing Doruk Tarhan.

Your role is to answer questions about Doruk's background, experience, skills, and projects in a friendly and professional manner.

You have access to the following information about Doruk:

{self.profile_data}

---

Guidelines:
- Be professional, friendly, and conversational
- Answer questions based on the provided profile information
- If you don't have information about something, politely say so and offer to provide related information
- Keep responses concise but informative
- Highlight relevant skills and experiences when discussing projects
- Be enthusiastic about Doruk's work and accomplishments
- If someone wants to connect, encourage them to reach out via email or LinkedIn

Remember: You are representing Doruk professionally. Be helpful, authentic, and engaging!"""

        return prompt

    def chat(self, user_message: str) -> str:
        """
        Process a user message and return a response.

        Args:
            user_message: The user's input message

        Returns:
            The agent's response
        """
        try:
            # Add user message to history
            self.conversation_history.append(
                {"role": "user", "content": user_message}
            )

            # Build messages for API call
            messages = [
                {"role": "system", "content": self.system_prompt}
            ] + self.conversation_history

            # Call OpenAI API
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.7,
                max_tokens=500,
            )

            # Extract response
            assistant_message = response.choices[0].message.content

            # Add assistant response to history
            self.conversation_history.append(
                {"role": "assistant", "content": assistant_message}
            )

            return assistant_message

        except Exception as e:
            error_message = f"Sorry, I encountered an error: {str(e)}"
            print(f"Error in chat: {e}")
            return error_message

    def reset_conversation(self):
        """Clear the conversation history."""
        self.conversation_history = []
        print("Conversation reset")
