# 📤 How to Push Project to GitHub Classroom

## Step-by-Step Guide

### Step 1: Check if Git is Installed
```bash
git --version
```

If not installed, download from: https://git-scm.com/downloads

### Step 2: Navigate to Your Project Folder
```bash
cd "C:\Users\Gokul Krishna N\OneDrive - Anna University\Desktop\Client"
```

### Step 3: Initialize Git Repository (if not already done)
```bash
git init
```

### Step 4: Add All Files to Git
```bash
git add .
```

### Step 5: Create Initial Commit
```bash
git commit -m "Initial commit: Clinical Workflow Automation Agent with Web UI"
```

### Step 6: Get Your GitHub Classroom Repository URL
1. Go to your GitHub Classroom assignment
2. Accept the assignment (if not done)
3. Copy the repository URL (e.g., `https://github.com/your-org/assignment-repo.git`)

### Step 7: Add Remote Repository
```bash
git remote add origin YOUR_REPOSITORY_URL
```

Replace `YOUR_REPOSITORY_URL` with your actual GitHub Classroom repository URL.

### Step 8: Push to GitHub
```bash
git branch -M main
git push -u origin main
```

## Alternative: Using GitHub Desktop (Easier)

### Option 1: GitHub Desktop
1. Download GitHub Desktop: https://desktop.github.com/
2. Sign in with your GitHub account
3. Click "File" → "Add Local Repository"
4. Select your project folder
5. Click "Publish repository"
6. Enter your GitHub Classroom repository URL
7. Click "Publish"

## Quick One-Line Commands (If Git is Already Set Up)

```bash
# Navigate to project
cd "C:\Users\Gokul Krishna N\OneDrive - Anna University\Desktop\Client"

# Initialize, add, commit, and push
git init
git add .
git commit -m "Clinical Workflow Automation Agent - Complete Project"
git branch -M main
git remote add origin YOUR_REPOSITORY_URL
git push -u origin main
```

## What Gets Pushed

✅ All Python files (.py)
✅ Configuration files (config.py, requirements.txt)
✅ Documentation (.md files)
✅ README.md
✅ UI files (app.py)
✅ All project components

❌ Will NOT push (due to .gitignore):
- .env files (API keys)
- __pycache__ folders
- .log files
- Virtual environment folders

## Troubleshooting

### If you get "remote origin already exists":
```bash
git remote remove origin
git remote add origin YOUR_REPOSITORY_URL
```

### If you get authentication errors:
1. Use GitHub Personal Access Token instead of password
2. Generate token: GitHub → Settings → Developer settings → Personal access tokens
3. Use token as password when pushing

### If files are too large:
```bash
# Check file sizes
git ls-files | xargs ls -lh

# Remove large files if needed (but keep them locally)
git rm --cached large_file.log
```

## Verify Your Push

1. Go to your GitHub Classroom repository
2. Check that all files are there
3. Verify README.md is visible
4. Check that all .py files are present

## Important Notes

⚠️ **Never push .env files** - They contain API keys
⚠️ **Check .gitignore** - Make sure sensitive files are ignored
✅ **All code files** - Should be pushed
✅ **Documentation** - Should be pushed
✅ **Requirements.txt** - Should be pushed

## Project Structure That Will Be Pushed

```
Client/
├── app.py                    ✅
├── agent.py                  ✅
├── agent_simple.py           ✅
├── api_client.py             ✅
├── config.py                 ✅
├── functions.py              ✅
├── logger.py                 ✅
├── main.py                   ✅
├── query.py                  ✅
├── run_ui.py                 ✅
├── run_with_input.py         ✅
├── schemas.py                ✅
├── requirements.txt          ✅
├── requirements_ui.txt       ✅
├── README.md                 ✅
├── .gitignore                ✅
└── All .md documentation     ✅
```

## Final Checklist

- [ ] Git is installed
- [ ] Project folder is ready
- [ ] .gitignore is present
- [ ] All files are added
- [ ] Initial commit is made
- [ ] GitHub Classroom repository URL is ready
- [ ] Remote is added
- [ ] Push is successful
- [ ] Files are visible on GitHub

Good luck with your submission! 🚀

