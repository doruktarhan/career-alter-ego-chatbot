---
title: Career Alter Ego - Doruk Tarhan
emoji: 💼
colorFrom: blue
colorTo: purple
sdk: gradio
sdk_version: 5.49.1
python_version: 3.12
app_file: app.py
pinned: false
license: mit
short_description: AI-powered career assistant using GPT-4o-mini
tags:
  - career
  - ai
  - openai
  - resume
  - chatbot
---

# 💼 Career Alter Ego Chatbot

> An AI-powered personal career assistant that represents your professional background in conversations

[![Live Demo](https://img.shields.io/badge/🚀_Live_Demo-HuggingFace_Spaces-yellow)](https://huggingface.co/spaces/doruktarhan6/career-alter-ego)
[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Gradio](https://img.shields.io/badge/Gradio-5.49.1-orange)](https://gradio.app/)
[![OpenAI](https://img.shields.io/badge/OpenAI-GPT--4o--mini-green)](https://openai.com/)

## 🎯 Overview

This project is an **intelligent chatbot** that acts as my professional alter ego, answering questions about my background, skills, experience, and projects. It uses RAG (Retrieval-Augmented Generation) principles to ground responses in real career documents like resumes, cover letters, and project descriptions.

**Live Demo**: [Chat with my Career Assistant](https://huggingface.co/spaces/doruktarhan6/career-alter-ego)

### Why I Built This

As a professional showcasing my work to recruiters and potential collaborators, I wanted to create an interactive way for people to learn about my background. This project demonstrates:

- **LLM Integration**: Working with OpenAI's API for conversational AI
- **Full-Stack Development**: From backend agent logic to frontend UI
- **Cloud Deployment**: End-to-end deployment on HuggingFace Spaces
- **Software Engineering**: Modular architecture, clean code, version control
- **AI/ML Applications**: Practical use of LLMs for real-world problems

---

## ✨ Features

### Core Functionality
- 🤖 **Conversational AI**: Natural language chat powered by GPT-4o-mini
- 📄 **Document Processing**: Automatically extracts text from PDFs and DOCX files
- 💬 **Interactive UI**: Clean, responsive chat interface built with Gradio
- 🔒 **Secure**: API keys managed via environment variables
- 🚀 **Cloud-Ready**: One-click deployment to HuggingFace Spaces

### Technical Features
- **Modular Architecture**: Separation of concerns (agent, config, profile loader, UI)
- **Error Handling**: Graceful degradation and informative error messages
- **Conversation Memory**: Maintains context across multiple turns
- **Example Prompts**: Pre-configured questions to guide users
- **Extensible Design**: Easy to add new document types or features

---

## 🏗️ Architecture

```
┌─────────────────────────────────────────┐
│         Gradio Chat Interface           │
│         (User Interaction Layer)        │
└──────────────────┬──────────────────────┘
                   │
                   ↓
┌─────────────────────────────────────────┐
│          Career Agent                   │
│  - System prompt generation             │
│  - OpenAI API interaction               │
│  - Conversation management              │
└──────────────────┬──────────────────────┘
                   │
                   ↓
┌─────────────────────────────────────────┐
│        Profile Loader                   │
│  - PDF text extraction (pypdf)          │
│  - DOCX text extraction (python-docx)   │
│  - Text file loading                    │
└─────────────────────────────────────────┘
```

### Component Breakdown

| Component | Responsibility | Technologies |
|-----------|---------------|--------------|
| `app.py` | Gradio UI and entry point | Gradio 5.49.1 |
| `src/agent.py` | LLM orchestration and conversation logic | OpenAI API |
| `src/profile_loader.py` | Document parsing and text extraction | pypdf, python-docx |
| `src/config.py` | Configuration and environment management | python-dotenv |

---

## 🛠️ Tech Stack

**Backend**:
- Python 3.10+
- OpenAI API (GPT-4o-mini)
- pypdf - PDF text extraction
- python-docx - DOCX text extraction

**Frontend**:
- Gradio 5.49.1 - Web UI framework

**Deployment**:
- HuggingFace Spaces (Free tier)
- Git LFS for binary file handling

**DevOps**:
- Git for version control
- Environment variable management
- Modular project structure

---

## 🚀 Quick Start

### Prerequisites

- Python 3.10 or higher
- OpenAI API key ([Get one here](https://platform.openai.com/api-keys))
- Git (for cloning and deployment)

### Local Development

1. **Clone the repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/career-alter-ego-chatbot.git
   cd career-alter-ego-chatbot
   ```

2. **Create a virtual environment**
   ```bash
   # Using uv (recommended - faster installation)
   uv venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate

   # OR using standard Python venv
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   # Using uv (recommended)
   uv pip install -r requirements.txt

   # OR using standard pip
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   ```bash
   cp .env.example .env
   # Edit .env and add your OpenAI API key
   ```

   Your `.env` file should contain:
   ```env
   OPENAI_API_KEY=your_actual_api_key_here
   OPENAI_MODEL=gpt-4o-mini
   GRADIO_SERVER_PORT=7860
   GRADIO_SHARE=False
   ```

5. **Add your documents**

   Place your career documents in `files_database/`:
   - Resume (PDF)
   - Cover Letter (DOCX)
   - Any other relevant documents (TXT, PDF, DOCX)

6. **Run the application**
   ```bash
   python app.py
   ```

7. **Open in browser**

   Navigate to `http://localhost:7860`

### Test the Agent

Before deploying, test that everything works:

```bash
python test_agent.py
```

This will verify that your documents load correctly and the OpenAI API is configured.

---

## 🌐 Deployment to HuggingFace Spaces

### Step-by-Step Guide

#### 1. Create a HuggingFace Account
- Sign up at [huggingface.co](https://huggingface.co/)
- Verify your email

#### 2. Create a New Space
- Go to [huggingface.co/spaces](https://huggingface.co/spaces)
- Click **"Create new Space"**
- Configure:
  - **Space name**: `career-alter-ego` (or your preferred name)
  - **License**: MIT or Apache 2.0
  - **SDK**: Gradio
  - **Hardware**: CPU (basic) - Free tier
  - **Visibility**: Public or Private

#### 3. Initialize Git LFS (Required for Binary Files)

```bash
# Install Git LFS (if not already installed)
brew install git-lfs  # macOS
# or: sudo apt install git-lfs  # Linux

# Initialize Git LFS
git lfs install

# Track binary file types
git lfs track "*.pdf"
git lfs track "*.docx"

# Add .gitattributes
git add .gitattributes
```

#### 4. Clone Your Space Repository

```bash
git clone https://huggingface.co/spaces/YOUR_USERNAME/career-alter-ego
cd career-alter-ego
```

#### 5. Copy Project Files

```bash
# Copy all necessary files
cp -r ../career-alter-ego-chatbot/src/ .
cp ../career-alter-ego-chatbot/app.py .
cp ../career-alter-ego-chatbot/requirements.txt .
cp ../career-alter-ego-chatbot/files_database/ .
```

**Important**: Create a `README.md` with HuggingFace YAML frontmatter:

```yaml
---
title: Career Chatbot - Your Name
emoji: 💼
colorFrom: blue
colorTo: purple
sdk: gradio
sdk_version: "5.49.1"
app_file: app.py
pinned: false
---

# Your Career Chatbot

[Your description here]
```

#### 6. Configure Secrets (API Keys)

**⚠️ CRITICAL**: Do NOT commit API keys to the repository!

1. Go to your Space settings: `https://huggingface.co/spaces/YOUR_USERNAME/career-alter-ego/settings`
2. Navigate to **"Variables and secrets"**
3. Add the following secrets:
   - **Name**: `OPENAI_API_KEY`
     **Value**: Your OpenAI API key
   - **Name**: `OPENAI_MODEL`
     **Value**: `gpt-4o-mini`

#### 7. Push to HuggingFace

```bash
# Add all files
git add .

# Commit
git commit -m "Initial deployment of career chatbot"

# Push to HuggingFace
git push
```

#### 8. Monitor Deployment

- Visit your Space URL: `https://huggingface.co/spaces/YOUR_USERNAME/career-alter-ego`
- Check the **"Logs"** tab for build progress
- Wait 2-5 minutes for build and deployment

#### 9. Test Your Live Chatbot

Once the Space shows **"Running"** status:
- Click on the Space URL
- Try the example questions
- Verify responses are accurate

---

## 📁 Project Structure

```
career-alter-ego-chatbot/
│
├── app.py                      # Main Gradio application (entry point)
├── requirements.txt            # Python dependencies
├── .env.example                # Environment variable template
├── .gitignore                  # Git ignore rules
├── test_agent.py              # Testing script
│
├── src/                        # Core application code
│   ├── __init__.py            # Package initialization
│   ├── agent.py               # Career agent logic (LLM orchestration)
│   ├── config.py              # Configuration management
│   └── profile_loader.py      # Document text extraction
│
├── files_database/            # Your profile documents (not in Git)
│   ├── resume.pdf
│   ├── cover_letter.docx
│   └── ...
│
├── docs/                      # Documentation
│   ├── ARCHITECTURE.md        # System architecture details
│   └── DEPLOYMENT.md          # Deployment guide
│
└── data/                      # Processed data (empty, for future use)
```

---

## 🔧 Configuration

### Environment Variables

| Variable | Description | Default | Required |
|----------|-------------|---------|----------|
| `OPENAI_API_KEY` | Your OpenAI API key | - | ✅ Yes |
| `OPENAI_MODEL` | Model to use | `gpt-4o-mini` | No |
| `GRADIO_SERVER_PORT` | Local server port | `7860` | No |
| `GRADIO_SHARE` | Create public URL | `False` | No |

### Supported Document Formats

The profile loader automatically processes:
- **PDF** files (`.pdf`) - via pypdf
- **DOCX** files (`.docx`) - via python-docx
- **Text** files (`.txt`) - native Python

---

## 🧪 Testing

### Manual Testing

```bash
# Test the agent directly
python test_agent.py
```

### Local Testing

```bash
# Run the app locally
python app.py

# Open http://localhost:7860
# Try example questions and verify responses
```

---

## 🔮 Future Enhancements

Planned features for future iterations:

- [ ] **Custom UI Buttons**: Implement gr.Blocks with gr.ClearButton for custom clear/retry/undo functionality
- [ ] **RAG with Vector Database**: Use ChromaDB or Pinance for semantic search over larger document collections
- [ ] **Multi-Language Support**: Respond in multiple languages
- [ ] **Conversation Analytics**: Track common questions and user engagement
- [ ] **Email Notifications**: Get notified when someone wants to connect
- [ ] **Enhanced UI**: Add avatars, typing indicators, and message reactions
- [ ] **Export Conversations**: Allow users to download chat transcripts
- [ ] **Voice Input**: Add speech-to-text for voice questions
- [ ] **Custom Prompts**: Allow users to customize the agent's personality

---

## 📊 Cost Considerations

### OpenAI API Costs

This chatbot uses **GPT-4o-mini**, which is very cost-effective:

| Metric | Cost |
|--------|------|
| Input tokens | ~$0.15 per 1M tokens |
| Output tokens | ~$0.60 per 1M tokens |
| Average conversation | ~$0.01 - $0.05 |

**Estimated monthly cost**: $5-20 depending on traffic

### HuggingFace Spaces

- **Free tier**: CPU Basic (sufficient for this app)
- **Paid tiers**: Available for faster hardware or guaranteed uptime

---

## 🤝 Contributing

This is a personal portfolio project, but I welcome feedback and suggestions!

If you find bugs or have ideas:
1. Open an issue on GitHub
2. Fork the repo and submit a pull request
3. Reach out via email or LinkedIn

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

## 📬 Contact

**Doruk Tarhan**
- Email: [doruktarhan@gmail.com](mailto:doruktarhan@gmail.com)
- LinkedIn: [linkedin.com/in/doruktarhan](https://www.linkedin.com/in/doruk-tarhan-28285b173/)
- GitHub: [@doruktarhan](https://github.com/doruktarhan)
- Live Demo: [Career Chatbot](https://huggingface.co/spaces/doruktarhan6/career-alter-ego)

---

## 🙏 Acknowledgments

- **OpenAI** for the GPT API
- **HuggingFace** for free Spaces hosting
- **Gradio** for the excellent UI framework
- The open-source community for inspiring this project

---

## 📝 Recent Updates

**November 2025 - Gradio 5.x Migration**
- Upgraded to Gradio 5.49.1 for improved stability and performance
- Removed deprecated button parameters (`retry_btn`, `undo_btn`, `clear_btn`) that were removed in Gradio 5.0
- Added `type="messages"` to Chatbot component to fix deprecation warnings
- Switched to simpler `ChatInterface` implementation for better compatibility
- Documented future enhancement path: custom buttons using `gr.Blocks` with `gr.ClearButton`

**Environment Setup**
- Added support for `uv` package manager for faster dependency installation
- Maintained backward compatibility with standard `pip` installation

---

**Built with ❤️ as a portfolio project to demonstrate AI/ML engineering skills**

*Last updated: November 2025*
