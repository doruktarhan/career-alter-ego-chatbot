# Git Workflow - Dual Remote Setup

This project uses a **dual-remote Git setup** to maintain both a GitHub repository (for version control and collaboration) and a HuggingFace Space (for live deployment).

---

## Repository Overview

### GitHub (Origin)
- **URL:** `https://github.com/doruktarhan/career-alter-ego-chatbot`
- **Purpose:** Source code version control, collaboration, and backup
- **Visibility:** Public repository
- **What's included:**
  - Source code (`app.py`, `src/`)
  - Documentation (README, DEPLOYMENT, ARCHITECTURE)
  - Configuration templates (`.env.example`)
  - Dependencies (`requirements.txt`)
- **What's excluded:**
  - Personal documents (`files_database/` - via `.gitignore`)
  - Environment variables (`.env`)
  - Virtual environments (`.venv/`)

### HuggingFace (Huggingface Remote)
- **URL:** `https://huggingface.co/spaces/doruktarhan6/career-alter-ego`
- **Purpose:** Live deployment and public demo
- **Visibility:** Public Space
- **What's included:**
  - All source code (same as GitHub)
  - Personal documents (`files_database/` - tracked via Git LFS)
  - README with HuggingFace YAML frontmatter
- **Environment secrets:** Set via HuggingFace Spaces UI (not in code)

---

## First-Time Setup

### On Your Main Computer (Already Done)

If you're reading this, the setup is already complete. Skip to [Daily Workflow](#daily-workflow).

### On a New Computer

Follow these steps when cloning the project on a new machine:

#### Step 1: Clone from GitHub

```bash
git clone https://github.com/doruktarhan/career-alter-ego-chatbot
cd career-alter-ego-chatbot
```

#### Step 2: Install Git LFS (Required for HuggingFace)

```bash
# macOS
brew install git-lfs

# Ubuntu/Debian
sudo apt-get install git-lfs

# Initialize Git LFS
git lfs install
```

#### Step 3: Add HuggingFace as a Remote

```bash
git remote add huggingface https://YOUR_HF_USERNAME@huggingface.co/spaces/doruktarhan6/career-alter-ego
```

Replace `YOUR_HF_USERNAME` with your HuggingFace username (e.g., `doruktarhan6`).

#### Step 4: Verify Remotes

```bash
git remote -v
```

You should see:
```
origin      https://github.com/doruktarhan/career-alter-ego-chatbot (fetch)
origin      https://github.com/doruktarhan/career-alter-ego-chatbot (push)
huggingface https://doruktarhan6@huggingface.co/spaces/doruktarhan6/career-alter-ego (fetch)
huggingface https://doruktarhan6@huggingface.co/spaces/doruktarhan6/career-alter-ego (push)
```

#### Step 5: Set Up Local Environment

```bash
# Create virtual environment
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
uv pip install -r requirements.txt

# Create .env file
cp .env.example .env
# Edit .env and add your OPENAI_API_KEY
```

---

## Daily Workflow

### Making Changes and Committing

```bash
# 1. Make your code changes
# Edit files as needed

# 2. Stage changes
git add .

# 3. Commit changes
git commit -m "Your descriptive commit message"
```

### Pushing to GitHub Only

When you want to save your work to GitHub without deploying to HuggingFace:

```bash
git push origin main
```

### Pushing to HuggingFace Only

When you want to deploy to HuggingFace without updating GitHub:

```bash
git push huggingface main
```

**Note:** This will automatically rebuild and redeploy the Space.

### Pushing to Both Remotes

When you want to update both GitHub and HuggingFace:

```bash
# Push to GitHub
git push origin main

# Push to HuggingFace (triggers deployment)
git push huggingface main
```

Or use a single command to push to all remotes:

```bash
git push --all
```

---

## Branch Strategy

### Main Branch
- **Purpose:** Stable, production-ready code
- **Deployment:** Deployed to HuggingFace Spaces
- **Protection:** Should always be working code

### Development Branch (Optional)
- **Purpose:** Active development and experiments
- **Workflow:** Merge to `main` when stable
- **Deployment:** Not automatically deployed

### Deployment Branch
- **Purpose:** Temporary branch for deployment-specific changes
- **Usage:** Used during initial setup, can be merged to main

---

## Common Operations

### Pulling Latest Changes

```bash
# From GitHub
git pull origin main

# From HuggingFace
git pull huggingface main
```

### Checking Remote Status

```bash
# See all remotes
git remote -v

# See which remote you're tracking
git branch -vv
```

### Updating Personal Documents (HuggingFace Only)

If you need to update your resume or cover letter:

```bash
# Copy updated files to files_database/
cp ~/path/to/new-resume.pdf files_database/resume_doruk_tarhan.pdf

# Commit and push to HuggingFace only
git add files_database/
git commit -m "Update resume"
git push huggingface main

# Do NOT push to GitHub (documents are in .gitignore)
```

---

## HuggingFace Deployment

### Automatic Deployment

When you push to the `huggingface` remote, HuggingFace Spaces will:
1. Detect the push
2. Build a new container with updated code
3. Install dependencies from `requirements.txt`
4. Launch the Gradio app
5. Make it live at https://huggingface.co/spaces/doruktarhan6/career-alter-ego

**Build time:** 2-3 minutes

### Monitoring Deployment

1. Go to your Space: https://huggingface.co/spaces/doruktarhan6/career-alter-ego
2. Check the status indicator:
   - 🔴 **Building** - Deployment in progress
   - 🟢 **Running** - Successfully deployed
   - 🔴 **Runtime error** - Check logs

3. View build logs: Click on **"Logs"** in the Space settings

### Environment Secrets

Environment variables (like `OPENAI_API_KEY`) are NOT in the code. To update them:

1. Go to: https://huggingface.co/spaces/doruktarhan6/career-alter-ego/settings
2. Navigate to **"Variables and secrets"**
3. Add/update secrets
4. Click **"Factory reboot"** to restart the Space

---

## Troubleshooting

### Problem: Authentication Failed When Pushing

**Symptoms:**
```
remote: Invalid username or password.
fatal: Authentication failed
```

**Solution:**
1. Generate a HuggingFace access token: https://huggingface.co/settings/tokens
2. Use the token as your password when prompted
3. Or configure git credential helper:
   ```bash
   git config credential.helper store
   ```

### Problem: Git LFS Files Not Uploading

**Symptoms:**
```
Your push was rejected because it contains binary files.
```

**Solution:**
1. Ensure Git LFS is installed: `git lfs version`
2. Initialize LFS: `git lfs install`
3. Check tracked files: `git lfs ls-files`
4. If files aren't tracked, migrate them:
   ```bash
   git lfs migrate import --include="*.pdf,*.docx"
   ```

### Problem: HuggingFace Space Not Updating

**Symptoms:** Pushed code but Space shows old version

**Solution:**
1. Check build logs for errors
2. Hard refresh the Space page (Cmd+Shift+R / Ctrl+Shift+R)
3. Try factory reboot: Space settings → Factory reboot

### Problem: Conflicts Between GitHub and HuggingFace

**Symptoms:**
```
! [rejected] main -> main (non-fast-forward)
```

**Solution:**
1. Pull from the conflicting remote first:
   ```bash
   git pull huggingface main
   ```
2. Resolve any conflicts
3. Push again

---

## Best Practices

### Do's ✅

- **Always commit with descriptive messages**
- **Test locally before pushing to HuggingFace**
- **Keep `.env` out of version control**
- **Use `.gitignore` for sensitive files**
- **Pull before pushing if working from multiple computers**
- **Check HuggingFace build logs after deployment**

### Don'ts ❌

- **Don't commit API keys or secrets to either repository**
- **Don't force push to `main` branch**
- **Don't push untested code directly to HuggingFace**
- **Don't commit personal documents to GitHub**
- **Don't bypass Git LFS for binary files on HuggingFace**

---

## Quick Reference

### Essential Commands

```bash
# Check status
git status

# View remotes
git remote -v

# Push to GitHub
git push origin main

# Push to HuggingFace
git push huggingface main

# Pull latest from GitHub
git pull origin main

# Check current branch
git branch

# Switch branches
git checkout <branch-name>
```

### File Locations

- **Source code:** `app.py`, `src/`
- **Documentation:** `README.md`, `DEPLOYMENT.md`, `ARCHITECTURE.md`, `GIT_WORKFLOW.md`
- **Configuration:** `.env.example`, `requirements.txt`
- **Personal documents:** `files_database/` (excluded from GitHub)
- **Virtual environment:** `.venv/` (excluded from both)

---

## Getting Help

If you encounter issues not covered in this guide:

1. **Check HuggingFace Spaces documentation:** https://huggingface.co/docs/hub/spaces
2. **Check Gradio documentation:** https://gradio.app/docs
3. **Review Git documentation:** https://git-scm.com/doc
4. **Check project issues:** https://github.com/doruktarhan/career-alter-ego-chatbot/issues

---

**Last updated:** November 2025
