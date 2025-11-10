"""
Career Chatbot - Main Gradio Application
"""

import gradio as gr
from src.agent import CareerAgent
from src.config import Config

# Initialize the agent (this happens once when the app starts)
print("Initializing Career Chatbot...")
agent = CareerAgent()
print("Career Chatbot ready!")


def chat_function(message: str, history: list) -> str:
    """
    Process a chat message.

    Args:
        message: User's input message
        history: Chat history (Gradio provides this)

    Returns:
        Agent's response
    """
    response = agent.chat(message)
    return response


# Create Gradio interface using ChatInterface (standalone, not inside Blocks)
demo = gr.ChatInterface(
    fn=chat_function,
    title="💼 Career Chatbot - Doruk Tarhan",
    description="Ask me anything about Doruk Tarhan's background, experience, skills, or projects!",
    chatbot=gr.Chatbot(height=500),
    textbox=gr.Textbox(
        placeholder="Ask me about Doruk's experience, skills, or projects...",
        container=False,
        scale=7,
    ),
    examples=[
        "What's Doruk's background?",
        "Tell me about his experience with AI/ML",
        "What projects has he worked on?",
        "What are his technical skills?",
        "What's his educational background?",
    ],
    retry_btn=None,
    undo_btn=None,
    clear_btn="Clear Conversation",
)

# Launch the app
if __name__ == "__main__":
    demo.launch(
        server_port=Config.GRADIO_SERVER_PORT,
        share=Config.GRADIO_SHARE,
        show_error=True,
    )
