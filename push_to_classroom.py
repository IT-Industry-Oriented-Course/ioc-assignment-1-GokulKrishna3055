"""
Automated script to push project to GitHub Classroom
"""
import subprocess
import sys
import os
from pathlib import Path

def run_command(cmd, check=True):
    """Run a shell command and return the result."""
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, check=check)
        return result.stdout.strip(), result.stderr.strip(), result.returncode
    except subprocess.CalledProcessError as e:
        return e.stdout.strip(), e.stderr.strip(), e.returncode

def check_git_installed():
    """Check if git is installed."""
    stdout, stderr, code = run_command("git --version", check=False)
    if code != 0:
        print("❌ Git is not installed!")
        print("Please install Git from: https://git-scm.com/downloads")
        return False
    print(f"✅ Git is installed: {stdout}")
    return True

def initialize_git():
    """Initialize git repository if not already done."""
    if os.path.exists(".git"):
        print("✅ Git repository already initialized")
        return True
    
    print("📦 Initializing Git repository...")
    stdout, stderr, code = run_command("git init", check=False)
    if code != 0:
        print(f"❌ Error initializing git: {stderr}")
        return False
    print("✅ Git repository initialized")
    return True

def add_files():
    """Add all files to git."""
    print("📝 Adding all files to git...")
    stdout, stderr, code = run_command("git add .", check=False)
    if code != 0:
        print(f"❌ Error adding files: {stderr}")
        return False
    
    # Check what was added
    stdout, stderr, code = run_command("git status --short", check=False)
    if stdout:
        print("✅ Files added:")
        print(stdout[:500])  # Show first 500 chars
    else:
        print("⚠️  No files to add (might already be committed)")
    return True

def create_commit():
    """Create initial commit."""
    print("💾 Creating commit...")
    commit_message = "Clinical Workflow Automation Agent - Complete Project with Web UI"
    stdout, stderr, code = run_command(f'git commit -m "{commit_message}"', check=False)
    if code != 0:
        if "nothing to commit" in stderr.lower():
            print("ℹ️  Nothing to commit (all changes already committed)")
            return True
        print(f"❌ Error creating commit: {stderr}")
        return False
    print("✅ Commit created successfully")
    return True

def set_branch():
    """Set branch to main."""
    print("🌿 Setting branch to main...")
    stdout, stderr, code = run_command("git branch -M main", check=False)
    if code != 0:
        print(f"⚠️  Warning: {stderr}")
    else:
        print("✅ Branch set to main")
    return True

def get_repo_url():
    """Get repository URL from user."""
    print("\n" + "="*60)
    print("📋 NEXT STEPS - Get Your Repository URL")
    print("="*60)
    print("\n1. Go to: https://classroom.github.com/a/HkHTIwfX")
    print("2. Sign in to GitHub if needed")
    print("3. Accept the assignment (if not already done)")
    print("4. Click on your repository link")
    print("5. Click the green 'Code' button")
    print("6. Copy the HTTPS URL")
    print("\nExample URL format:")
    print("   https://github.com/YOUR-ORG/YOUR-USERNAME-REPO.git")
    print("\n" + "="*60)
    
    repo_url = input("\n📥 Paste your GitHub Classroom repository URL here: ").strip()
    
    if not repo_url:
        print("❌ No URL provided. Exiting.")
        return None
    
    if not repo_url.startswith("http"):
        print("⚠️  URL doesn't look valid. Make sure it starts with https://")
        confirm = input("Continue anyway? (y/n): ").strip().lower()
        if confirm != 'y':
            return None
    
    return repo_url

def add_remote(repo_url):
    """Add remote repository."""
    print(f"\n🔗 Adding remote repository: {repo_url}")
    
    # Check if remote already exists
    stdout, stderr, code = run_command("git remote -v", check=False)
    if "origin" in stdout:
        print("⚠️  Remote 'origin' already exists")
        overwrite = input("Remove existing remote and add new one? (y/n): ").strip().lower()
        if overwrite == 'y':
            run_command("git remote remove origin", check=False)
        else:
            print("❌ Keeping existing remote. Exiting.")
            return False
    
    stdout, stderr, code = run_command(f'git remote add origin "{repo_url}"', check=False)
    if code != 0:
        print(f"❌ Error adding remote: {stderr}")
        return False
    print("✅ Remote added successfully")
    return True

def push_to_github():
    """Push to GitHub."""
    print("\n🚀 Pushing to GitHub...")
    print("This may ask for your GitHub username and password/token.")
    print("If using password, you may need a Personal Access Token.")
    print("Get token from: https://github.com/settings/tokens")
    print()
    
    stdout, stderr, code = run_command("git push -u origin main", check=False)
    if code != 0:
        print(f"\n❌ Error pushing to GitHub:")
        print(stderr)
        print("\n💡 Common issues:")
        print("   - Authentication failed: Use Personal Access Token instead of password")
        print("   - Repository not found: Make sure you accepted the assignment")
        print("   - Permission denied: Check repository URL")
        return False
    
    print("\n✅ Successfully pushed to GitHub!")
    print(f"📦 Your code is now in: {stdout.split()[-1] if stdout else 'GitHub'}")
    return True

def main():
    """Main function."""
    print("="*60)
    print("🚀 GitHub Classroom Push Assistant")
    print("="*60)
    print()
    
    # Check git
    if not check_git_installed():
        sys.exit(1)
    
    # Initialize git
    if not initialize_git():
        sys.exit(1)
    
    # Add files
    if not add_files():
        sys.exit(1)
    
    # Create commit
    if not create_commit():
        print("⚠️  Continuing anyway...")
    
    # Set branch
    set_branch()
    
    # Get repo URL
    repo_url = get_repo_url()
    if not repo_url:
        print("\n❌ No repository URL provided. Exiting.")
        print("\nYou can manually run:")
        print("  git remote add origin YOUR_REPO_URL")
        print("  git push -u origin main")
        sys.exit(1)
    
    # Add remote
    if not add_remote(repo_url):
        sys.exit(1)
    
    # Push
    if not push_to_github():
        print("\n⚠️  Push failed. You can try manually:")
        print(f"  git push -u origin main")
        sys.exit(1)
    
    print("\n" + "="*60)
    print("✅ SUCCESS! Your project has been pushed to GitHub Classroom!")
    print("="*60)
    print("\n📋 Next steps:")
    print("   1. Go to your GitHub Classroom repository")
    print("   2. Verify all files are there")
    print("   3. Check that README.md is visible")
    print("   4. Submit your assignment!")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Cancelled by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        sys.exit(1)

