# 📤 Push to GitHub Classroom - Step by Step

## Your Assignment Link
**https://classroom.github.com/a/HkHTIwfX**

## Quick Method (Automated)

### Step 1: Run the Python Script
```bash
python push_to_classroom.py
```

The script will:
- ✅ Check if Git is installed
- ✅ Initialize Git repository
- ✅ Add all files
- ✅ Create commit
- ✅ Guide you through getting your repository URL
- ✅ Push to GitHub

### Step 2: Follow the Prompts
The script will ask you to:
1. Go to the GitHub Classroom link
2. Accept the assignment (if not done)
3. Get your repository URL
4. Paste it when prompted

## Manual Method

### Step 1: Accept the Assignment
1. Go to: **https://classroom.github.com/a/HkHTIwfX**
2. Sign in to GitHub
3. Click "Accept this assignment"
4. Wait for repository to be created

### Step 2: Get Your Repository URL
1. After accepting, click on your repository link
2. Click the green "Code" button
3. Copy the HTTPS URL (e.g., `https://github.com/org/your-repo.git`)

### Step 3: Push Your Code

Open PowerShell/Command Prompt in your project folder:

```bash
# Navigate to project
cd "C:\Users\Gokul Krishna N\OneDrive - Anna University\Desktop\Client"

# Initialize Git (if not done)
git init

# Add all files
git add .

# Commit
git commit -m "Clinical Workflow Automation Agent - Complete Project"

# Set branch
git branch -M main

# Add your repository (replace with YOUR URL)
git remote add origin https://github.com/YOUR-ORG/YOUR-REPO.git

# Push
git push -u origin main
```

## Authentication

If asked for credentials:
- **Username**: Your GitHub username
- **Password**: Use a **Personal Access Token** (not your password)

### Create Personal Access Token:
1. Go to: https://github.com/settings/tokens
2. Click "Generate new token (classic)"
3. Select scopes: `repo` (full control)
4. Copy the token
5. Use token as password when pushing

## Verify Your Push

1. Go to your GitHub Classroom repository
2. Check that all files are visible:
   - ✅ app.py
   - ✅ agent.py, agent_simple.py
   - ✅ README.md
   - ✅ requirements.txt
   - ✅ All other .py files
3. Check README.md renders correctly

## Troubleshooting

### "Repository not found"
- Make sure you accepted the assignment
- Check the repository URL is correct

### "Authentication failed"
- Use Personal Access Token instead of password
- Make sure token has `repo` scope

### "Remote origin already exists"
```bash
git remote remove origin
git remote add origin YOUR_REPO_URL
```

### Files not showing
- Make sure you ran `git add .`
- Check `.gitignore` isn't excluding important files
- Verify commit was created: `git log`

## What Gets Pushed

✅ **Will be pushed:**
- All Python files
- README.md and documentation
- requirements.txt
- Configuration files
- UI files

❌ **Won't be pushed** (protected by .gitignore):
- .env files (API keys)
- .log files
- __pycache__ folders
- venv/ folders

## Need Help?

Run the automated script:
```bash
python push_to_classroom.py
```

It will guide you through each step!

