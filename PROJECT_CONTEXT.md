# Career Alter Ego Chatbot - Project Context

## Project Overview
This project serves as a Alter Ego chatbot that can retrive information about my CV and a short passage decribing myself. This chatbot will be also use several tools to send messages using off the self API products.

## Purpose
It will be useful for people who wants to know about my career, my porjects and also notifies me when someone tried to interact and learned my background.

## Target Users
No target user right now.

## Core Features (MVP)
1. Chat interface that represents you professionally
2. Access to your LinkedIn profile and summary
3. Tool: Record user contact details via Pushover
4. Tool: Record unanswered questions via Pushover
5. Deployed on HuggingFace Spaces

## Current Project Status

### Completed (November 2025)
- [x] Environment setup using `uv` package manager
- [x] Gradio 5.49.1 compatibility fixes implemented
- [x] Removed deprecated button parameters (`retry_btn`, `undo_btn`, `clear_btn`)
- [x] Added `type="messages"` to Chatbot component
- [x] Simplified to ChatInterface approach (Option 1)
- [x] OpenAI API integration tested successfully
- [x] Agent logic tested with test_agent.py
- [x] Ready for local Gradio testing and HuggingFace deployment

### In Progress
- [ ] Local Gradio testing with full UI
- [ ] HuggingFace Spaces deployment

## Future Enhancements (Post-MVP)
- [ ] Custom UI buttons using gr.Blocks with gr.ClearButton (Option 2)
- [ ] RAG system for research papers
- [ ] SQL database for conversation analytics
- [ ] More sophisticated tools
- [ ] Multi-language support

## Technology Stack
- **LLM**: OpenAI GPT-4o-mini
- **Framework**: Gradio 5.49.1 for UI
- **Notifications**: Pushover API
- **Deployment**: HuggingFace Spaces
- **Language**: Python 3.10+
- **Package Manager**: uv (with pip fallback)

## Recent Technical Changes

### Gradio 5.x Migration (November 2025)
The project was updated to work with Gradio 5.49.1, which introduced breaking changes from Gradio 4.x:

**What Changed:**
- **REMOVED:** `retry_btn`, `undo_btn`, and `clear_btn` parameters (removed in Gradio 5.0)
- **ADDED:** `type="messages"` to Chatbot component to fix deprecation warning
- **APPROACH:** Using simple ChatInterface implementation (Option 1)

**Future Enhancement Path (Option 2):**
For custom buttons functionality in the future:
```python
with gr.Blocks() as demo:
    chatbot = gr.Chatbot(type="messages")
    msg = gr.Textbox()
    clear = gr.ClearButton([msg, chatbot])
    msg.submit(chat_function, [msg, chatbot], [msg, chatbot])
```

This approach will allow custom clear/retry/undo buttons when needed.

## Out of Scope (For Now)
- Complex RAG systems
- Database integration
- Authentication/user management
- Multi-agent systems
- Custom UI buttons (planned for future)

## Success Criteria
- [x] Chatbot can answer questions about your background
- [x] Agent properly integrates with OpenAI API
- [ ] Tools are triggered appropriately
- [ ] Notifications work reliably
- [ ] Deployed and accessible via public URL
- [ ] Professional and engaging conversation
- [x] Compatible with Gradio 5.49.1

## Development Timeline
- Week 1: Setup, core agent, tools ✅
- Week 2: Gradio interface, testing ✅
- Week 3: Deployment, refinement (in progress)

---
*Last Updated: November 2025*
*Project Lead: Doruk Tarhan*