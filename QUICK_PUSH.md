# 🚀 Quick Push to GitHub Classroom

## Fastest Method (Windows)

### Option 1: Use the Batch File
```bash
push_to_github.bat
```

Then follow the instructions it shows.

### Option 2: Manual Commands

```bash
# 1. Navigate to project folder
cd "C:\Users\Gokul Krishna N\OneDrive - Anna University\Desktop\Client"

# 2. Initialize Git
git init

# 3. Add all files
git add .

# 4. Commit
git commit -m "Clinical Workflow Automation Agent - Complete Project"

# 5. Set branch
git branch -M main

# 6. Add your GitHub Classroom repository (replace URL)
git remote add origin https://github.com/YOUR-ORG/YOUR-REPO.git

# 7. Push
git push -u origin main
```

## Get Your Repository URL

1. Go to GitHub Classroom
2. Open your assignment
3. Click on your repository
4. Click "Code" button
5. Copy the HTTPS URL

## Important

✅ **DO push:**
- All .py files
- README.md
- requirements.txt
- Documentation files

❌ **DON'T push:**
- .env files (API keys)
- .log files
- __pycache__ folders
- venv/ folders

These are already in .gitignore, so they won't be pushed automatically.

## Need Help?

See `GITHUB_PUSH_GUIDE.md` for detailed instructions.

