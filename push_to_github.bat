@echo off
echo ========================================
echo  Push Project to GitHub Classroom
echo ========================================
echo.
echo Your Assignment Link: https://classroom.github.com/a/HkHTIwfX
echo.

REM Check if git is installed
git --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Git is not installed!
    echo Please install Git from: https://git-scm.com/downloads
    pause
    exit /b 1
)

echo Step 1: Initializing Git repository...
git init

echo.
echo Step 2: Adding all files...
git add .

echo.
echo Step 3: Creating initial commit...
git commit -m "Clinical Workflow Automation Agent - Complete Project with Web UI"

echo.
echo Step 4: Setting branch to main...
git branch -M main

echo.
echo ========================================
echo  IMPORTANT: Next Steps
echo ========================================
echo.
echo 1. Go to: https://classroom.github.com/a/HkHTIwfX
echo 2. Accept the assignment (if not done)
echo 3. Click on your repository
echo 4. Click "Code" button and copy the HTTPS URL
echo 5. Run these commands:
echo.
echo    git remote add origin YOUR_REPOSITORY_URL
echo    git push -u origin main
echo.
echo OR use the Python script for automated push:
echo    python push_to_classroom.py
echo.
echo Replace YOUR_REPOSITORY_URL with your actual GitHub URL
echo.
pause

