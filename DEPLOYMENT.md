# Deployment Guide - HuggingFace Spaces

This guide will help you deploy your Career Chatbot to HuggingFace Spaces.

## Prerequisites

1. A HuggingFace account (sign up at https://huggingface.co)
2. An OpenAI API key (get one at https://platform.openai.com/api-keys)
3. Your profile documents ready
4. Python 3.10+ installed locally
5. `uv` package manager (optional, but recommended for faster installs)

## Local Setup (Before Deployment)

### 1. Set Up Virtual Environment

```bash
# Using uv (recommended - faster)
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# OR using standard Python venv
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. Install Dependencies

```bash
# Using uv (recommended)
uv pip install -r requirements.txt

# OR using standard pip
pip install -r requirements.txt
```

### 3. Test Locally

```bash
# Test the agent first
python test_agent.py

# Then run the Gradio app
python app.py
```

Visit `http://localhost:7860` to verify everything works before deploying.

---

## Step-by-Step Deployment

### 1. Create a New Space

1. Go to https://huggingface.co/spaces
2. Click "Create new Space"
3. Choose:
   - **Owner**: Your username
   - **Space name**: `career-chatbot` (or your preferred name)
   - **License**: MIT or Apache 2.0
   - **SDK**: Gradio
   - **Hardware**: CPU (basic) - free tier is sufficient
   - **Visibility**: Public or Private (your choice)

### 2. Clone Your Space Repository

```bash
# Clone the space repository
git clone https://huggingface.co/spaces/YOUR_USERNAME/career-chatbot
cd career-chatbot

# Or if you prefer SSH
git clone git@hf.co:spaces/YOUR_USERNAME/career-chatbot
```

### 3. Copy Project Files

Copy all files from this project to your space repository:

```bash
# From your project directory
cp -r app.py src/ requirements.txt README.md YOUR_SPACE_DIR/

# Important: Do NOT copy .env file (it contains your API key)
# Do NOT copy files_database/ with your personal documents
```

### 4. Prepare Your Documents

For privacy and security:

**Option A: Include in Repository (Public Spaces)**
- Only if you're comfortable with documents being public
- Copy `files_database/` to your space repository
- Commit and push

**Option B: Use HuggingFace Secrets (Recommended)**
- Convert your documents to text files
- Add them as secrets in the HuggingFace UI
- Modify `profile_loader.py` to read from environment variables

**Option C: Small Text Summary**
- Create a `data/summary.txt` file with key points from your resume
- Much smaller and easier to manage
- Less detailed but sufficient for MVP

### 5. Set Environment Variables (Secrets)

1. Go to your Space settings: `https://huggingface.co/spaces/YOUR_USERNAME/career-chatbot/settings`
2. Click on "Variables and secrets"
3. Add the following secrets:
   - `OPENAI_API_KEY`: Your OpenAI API key
   - `OPENAI_MODEL`: `gpt-4o-mini` (optional, has default)

**Important**: Never commit your `.env` file or API keys to git!

### 6. Push to HuggingFace

```bash
cd YOUR_SPACE_DIR

# Add all files
git add .

# Commit
git commit -m "Initial deployment of career chatbot"

# Push to HuggingFace
git push
```

### 7. Monitor Build

1. Go to your Space URL: `https://huggingface.co/spaces/YOUR_USERNAME/career-chatbot`
2. Watch the build logs
3. Wait for "Running" status (usually 2-5 minutes)

### 8. Test Your Chatbot

Once deployed:
1. Visit your Space URL
2. Try the example questions
3. Verify it's loading your profile correctly

## Troubleshooting

### "OpenAI API key not set" Error
- Check that you added `OPENAI_API_KEY` in Space secrets
- Restart the Space after adding secrets

### "No profile documents found" Error
- Check that `files_database/` directory exists
- Or modify code to load from a different source

### Build Fails
- Check requirements.txt for typos
- View build logs for specific errors
- Ensure Python 3.10+ compatibility

### Profile Not Loading
- Check file paths in `config.py`
- Verify documents are in correct format (PDF, DOCX, TXT)
- Check build logs for loading errors

### Gradio 5.x Compatibility Issues
If you encounter errors related to Gradio interface:
- Ensure you're using Gradio 5.49.1 or higher (specified in `requirements.txt`)
- **Do NOT use** deprecated button parameters: `retry_btn`, `undo_btn`, `clear_btn` (removed in Gradio 5.0)
- Add `type="messages"` to Chatbot component to avoid deprecation warnings
- The current implementation uses simple `ChatInterface` for maximum compatibility
- For custom buttons in the future, use `gr.Blocks` with `gr.ClearButton` instead

## Cost Considerations

- **HuggingFace Spaces**: Free tier available (CPU basic)
- **OpenAI API**: Pay per token used
  - GPT-4o-mini: ~$0.15 per 1M input tokens, ~$0.60 per 1M output tokens
  - Estimated cost: ~$0.01-0.05 per conversation

## Updating Your Chatbot

To update your chatbot after deployment:

```bash
cd YOUR_SPACE_DIR

# Make changes to your files
# Then commit and push
git add .
git commit -m "Update chatbot"
git push
```

The Space will automatically rebuild and redeploy.

## Making Your Space Private

If you want to restrict access:

1. Go to Space settings
2. Change visibility to "Private"
3. Share access with specific users via their email/username

## Advanced: Custom Domain

HuggingFace Pro users can use custom domains:
1. Upgrade to HuggingFace Pro
2. Follow the custom domain setup guide in Space settings

---

## Quick Reference

- **Space URL**: `https://huggingface.co/spaces/YOUR_USERNAME/career-chatbot`
- **Settings**: Add `/settings` to your Space URL
- **Logs**: Available in the Space UI under "Logs" tab
- **Restart**: Go to Settings → Factory Reboot

---

*Good luck with your deployment! 🚀*
