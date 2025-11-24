# System Architecture - Career Alter Ego Chatbot

## Overview
This document describes the technical architecture, component interactions, and design decisions for the Career Alter Ego Chatbot.

## High-Level Architecture
```
┌─────────────────────────────────────┐
│       Gradio Interface              │
│       (app/gradio_app.py)           │
│   - Chat UI                         │
│   - User message handling           │
└──────────────┬──────────────────────┘
               │
               ↓
┌─────────────────────────────────────┐
│      Career Agent                    │
│      (src/agent.py)                  │
│   - System prompt generation        │
│   - OpenAI API interaction          │
│   - Tool calling orchestration      │
│   - Conversation management         │
└──────────────┬──────────────────────┘
               │
               ├─────────────────────────┐
               │                         │
               ↓                         ↓
    ┌──────────────────┐    ┌──────────────────────┐
    │ Profile Loader   │    │   Tools System       │
    │ (src/profile_    │    │   (src/tools.py)     │
    │  loader.py)      │    │                      │
    │ - LinkedIn PDF   │    │ - Tool schemas       │
    │ - Summary text   │    │ - Tool execution     │
    └──────────────────┘    └──────┬───────────────┘
                                   │
                                   ↓
                        ┌──────────────────────┐
                        │  Notifications       │
                        │  (src/notifications  │
                        │   .py)               │
                        │  - Pushover API      │
                        └──────────────────────┘
```

## Component Breakdown

### 1. Configuration Management (`src/config.py`)
**Purpose**: Centralized configuration and environment variable management

**Responsibilities**:
- Load environment variables from `.env` file
- Provide configuration constants to all modules
- Store API keys, file paths, and settings

**Key Settings**:
- OpenAI API key and model name
- Pushover API credentials
- File paths for profile data
- Gradio settings

**Design Decision**: 
Using a Config class instead of scattered env variables improves maintainability and makes it easy to add new settings.

---

### 2. Profile Loader (`src/profile_loader.py`)
**Purpose**: Load and manage profile data from files

**Responsibilities**:
- Extract text from LinkedIn PDF
- Load summary text file
- Provide clean, formatted profile data to the agent

**Data Flow**:
```
LinkedIn PDF → PdfReader → Text Extraction → Profile String
Summary.txt → File Read → Profile String
```

**Design Decision**: 
Separate module for data loading allows easy addition of new data sources (resume PDFs, project files, etc.) without modifying agent logic.

**Dependencies**:
- `pypdf` for PDF text extraction
- `config.py` for file paths

---

### 3. Notifications (`src/notifications.py`)
**Purpose**: Send notifications via Pushover API

**Responsibilities**:
- Send formatted messages to Pushover
- Handle API errors gracefully
- Log notification attempts

**API Integration**:
- Endpoint: `https://api.pushover.net/1/messages.json`
- Method: POST
- Required fields: token, user, message

**Design Decision**: 
Isolated notification logic makes it easy to add other notification channels (email, SMS, Slack) later without touching tool code.

---

### 4. Tools System (`src/tools.py`)
**Purpose**: Define and execute custom tools for the agent

**Responsibilities**:
- Define tool schemas in OpenAI format
- Implement tool execution functions
- Maintain tool registry for dynamic execution
- Handle tool errors

**Tool Structure**:
```python
Tool = {
    "Implementation": Python function,
    "Schema": OpenAI JSON schema,
    "Registration": Entry in TOOL_FUNCTIONS dict
}
```

**Current Tools**:

1. **record_user_details**
   - Captures user email, name, and notes
   - Sends notification via Pushover
   - Returns success status

2. **record_unknown_question**
   - Logs questions the agent cannot answer
   - Sends notification via Pushover
   - Returns success status

**Design Decision**: 
Tool registry pattern allows easy addition of new tools. Each tool is self-contained with its schema and implementation.

---

### 5. Career Agent (`src/agent.py`)
**Purpose**: Main orchestrator - manages conversations and tool execution

**Responsibilities**:
- Build system prompt with profile context
- Manage conversation with OpenAI API
- Handle tool calling loop
- Process tool results and continue conversation

**Conversation Flow**:
```
1. User sends message
   ↓
2. Agent builds message list (system + history + user message)
   ↓
3. Send to OpenAI API with tools
   ↓
4. If finish_reason == "tool_calls":
   ├─→ Execute tool(s)
   ├─→ Add results to message list
   └─→ Loop back to step 3
   ↓
5. If finish_reason == "stop":
   └─→ Return final response
```

**System Prompt Strategy**:
- Inject profile data (LinkedIn + summary)
- Define personality and behavior guidelines
- Specify when to use each tool
- Emphasize professional tone

**Design Decision**: 
Tool calling loop with max iterations prevents infinite loops while allowing multiple tool calls per conversation turn.

**Dependencies**:
- `openai` for LLM interaction
- `config.py` for model settings
- `profile_loader.py` for profile data
- `tools.py` for tool execution

---

### 6. Gradio Interface (`app.py`)
**Purpose**: Web-based chat UI for users

**Responsibilities**:
- Render chat interface
- Handle user input
- Display agent responses
- Manage conversation history

**UI Components**:
- Chat interface with message history (using `gr.Chatbot` with `type="messages"`)
- Input textbox
- Example prompts
- Title and description

**Implementation Details**:
- Uses `gr.ChatInterface` for simple, stable implementation
- Compatible with Gradio 5.49.1
- Removed deprecated parameters: `retry_btn`, `undo_btn`, `clear_btn` (removed in Gradio 5.0)
- Added `type="messages"` to Chatbot component to prevent deprecation warnings

**Design Decision**:
Separate app file keeps UI code isolated. Current implementation uses simple ChatInterface (Option 1) for maximum compatibility. Future enhancements can use gr.Blocks with gr.ClearButton for custom buttons (Option 2).

---

## Data Flow

### Typical Conversation Flow:
```
1. User: "What's your background in AI?"
   ↓
2. Gradio Interface → CareerAgent.chat()
   ↓
3. Agent builds context with profile data
   ↓
4. OpenAI API processes message (no tools needed)
   ↓
5. Agent returns response about AI background
   ↓
6. Gradio displays response

---

1. User: "I'd like to connect - my email is user@example.com"
   ↓
2. Gradio Interface → CareerAgent.chat()
   ↓
3. Agent recognizes contact info
   ↓
4. OpenAI API calls "record_user_details" tool
   ↓
5. Tool executes → Sends Pushover notification
   ↓
6. Tool result added to conversation
   ↓
7. OpenAI API generates confirmation message
   ↓
8. Agent returns: "Thanks! I've recorded your email..."
   ↓
9. Gradio displays response
```

---

## Key Design Decisions

### 1. **Modular Architecture**
**Decision**: Separate concerns into distinct modules (agent, tools, notifications, etc.)

**Rationale**: 
- Easy to test individual components
- Easy to extend (add new tools, data sources)
- Clear separation of responsibilities
- Agent can be swapped (OpenAI → Claude) without touching tools

### 2. **Tool Registry Pattern**
**Decision**: Use a dictionary to map tool names to functions

**Rationale**:
- Dynamic tool execution
- Easy to add new tools without modifying agent code
- Centralized tool management

### 3. **Profile Data Loading at Initialization**
**Decision**: Load all profile data once when agent starts

**Rationale**:
- Faster response times (no file I/O per message)
- Profile data rarely changes
- Simple to implement

**Trade-off**: Profile updates require restart. Acceptable for MVP.

### 4. **Simple Error Handling**
**Decision**: Try-catch blocks with logging, graceful degradation

**Rationale**:
- User should never see crashes
- Logs help debugging
- Agent can continue even if one component fails

### 5. **OpenAI Tool Calling (Native)**
**Decision**: Use OpenAI's native tool calling instead of parsing responses

**Rationale**:
- More reliable than prompt engineering
- Structured tool invocation
- Built-in schema validation

---

## Dependencies

### Core Dependencies:
- `openai`: LLM provider
- `gradio==5.49.1`: Web UI framework
- `pypdf`: PDF text extraction
- `python-docx`: DOCX text extraction
- `python-dotenv`: Environment variable management
- `requests`: HTTP requests for Pushover

### Why These Choices:
- **OpenAI**: Well-documented, reliable tool calling
- **Gradio 5.49.1**: Fast prototyping, HuggingFace integration, improved stability
- **pypdf**: Lightweight, good for simple PDFs
- **python-docx**: Standard for DOCX parsing
- **python-dotenv**: Standard for config management

### Development Tools:
- **uv**: Fast Python package installer (optional, but recommended)
- Standard pip also supported for compatibility

---

## Security Considerations

1. **API Keys**: 
   - Stored in `.env` file (not committed to git)
   - Accessed only through Config class

2. **User Data**:
   - Email addresses sent via HTTPS (Pushover)
   - No persistent storage (privacy-friendly)

3. **Input Validation**:
   - OpenAI handles tool parameter validation
   - Agent has max iteration limit to prevent abuse

---

## Future Architecture Changes

### When Adding Custom UI Buttons (Option 2):
```
Modify: app.py
    - Replace gr.ChatInterface with gr.Blocks
    - Add gr.ClearButton for custom clear functionality
    - Optionally add custom retry/undo buttons
    - Maintain message history management

Example implementation:
with gr.Blocks() as demo:
    chatbot = gr.Chatbot(type="messages", height=500)
    msg = gr.Textbox(placeholder="Ask me...")
    clear = gr.ClearButton([msg, chatbot])
    msg.submit(chat_function, [msg, chatbot], [msg, chatbot])
```

### When Adding RAG:
```
Add: src/rag.py
    - Vector database integration
    - Document embedding
    - Similarity search

Modify: src/agent.py
    - Add RAG tool to retrieve relevant docs
    - Update system prompt with RAG context
```

### When Adding SQL Database:
```
Add: src/database.py
    - Database connection
    - Conversation logging
    - Analytics queries

Add Tool: query_analytics
    - Natural language → SQL
    - Execute and return results
```

---

## Testing Strategy

### Unit Tests:
- Each module tested independently
- Mock external APIs (OpenAI, Pushover)

### Integration Tests:
- Agent + Tools interaction
- Profile loading + Agent

### End-to-End Tests:
- Full conversation flows
- Tool triggering scenarios

---

## Recent Architecture Updates

### November 2025 - Gradio 5.x Migration

**Changes Made:**
- Updated from Gradio 4.x to Gradio 5.49.1
- Removed deprecated button parameters from ChatInterface implementation
- Added `type="messages"` parameter to Chatbot component
- Simplified interface using gr.ChatInterface for better compatibility

**Impact:**
- Improved stability and compatibility with latest Gradio version
- Cleaner, more maintainable UI code
- Better alignment with Gradio best practices
- Foundation for future custom button implementation using gr.Blocks

**Breaking Changes from Gradio 4.x:**
- `retry_btn`, `undo_btn`, `clear_btn` parameters no longer supported in ChatInterface
- Chatbot component requires `type="messages"` to avoid deprecation warnings
- Alternative: Use gr.Blocks with gr.ClearButton for custom button functionality

---

*Last Updated: November 2025*
*Architect: Doruk Tarhan*