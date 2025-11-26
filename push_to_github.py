#!/usr/bin/env python3
"""
Push Lewis Navigator to GitHub repository using GitPython
"""

import subprocess
import sys
import os
from pathlib import Path

def run_command(cmd, cwd=None):
    """Run a command and return output"""
    try:
        result = subprocess.run(
            cmd,
            shell=True,
            cwd=cwd,
            capture_output=True,
            text=True
        )
        return result.returncode, result.stdout, result.stderr
    except Exception as e:
        return 1, "", str(e)

def main():
    project_dir = r"c:\Users\Dylan\Desktop\NAVIGATOR"
    github_url = "https://github.com/lewisanesu5/GPS-Navigator.git"
    
    print("=" * 60)
    print("Lewis Navigator - GitHub Push")
    print("=" * 60)
    print()
    
    # Check if we have git
    print("1. Checking for git...")
    code, out, err = run_command("git --version")
    if code != 0:
        print("❌ Git not found. Trying to install...")
        code, out, err = run_command("winget install --id Git.Git -e --source winget")
        if code != 0:
            print("❌ Failed to install git")
            print("Please install git manually from: https://git-scm.com/download/win")
            return False
    print(f"✅ {out.strip()}")
    print()
    
    # Navigate to project
    os.chdir(project_dir)
    print(f"2. Working in: {project_dir}")
    print()
    
    # Check if git is initialized
    print("3. Checking git status...")
    code, out, err = run_command("git status")
    if code != 0:
        print("   Initializing git repository...")
        run_command("git init")
        run_command("git config user.email 'developer@example.com'")
        run_command("git config user.name 'Lewis Navigator'")
    
    code, out, err = run_command("git status")
    if code == 0:
        print("✅ Git repository ready")
    print()
    
    # Check existing remote
    print("4. Checking remote configuration...")
    code, out, err = run_command("git remote -v")
    if "origin" in out:
        print("   Removing existing origin...")
        run_command("git remote remove origin")
    
    print(f"   Adding remote: {github_url}")
    code, out, err = run_command(f'git remote add origin "{github_url}"')
    if code == 0:
        print("✅ Remote configured")
    else:
        print(f"❌ Error: {err}")
        return False
    print()
    
    # Stage all files
    print("5. Staging all files...")
    code, out, err = run_command("git add .")
    if code == 0:
        print("✅ Files staged")
    else:
        print(f"❌ Error: {err}")
        return False
    print()
    
    # Check if there are changes to commit
    print("6. Checking for changes...")
    code, out, err = run_command("git status --porcelain")
    if not out.strip():
        print("ℹ️  No changes to commit")
    else:
        print(f"✅ Found {len(out.strip().split(chr(10)))} changes")
        
        # Commit
        print("7. Creating commit...")
        commit_msg = "Lewis Navigator: Complete PWA with voice commands, analytics, and offline support"
        code, out, err = run_command(f'git commit -m "{commit_msg}"')
        if code == 0:
            print("✅ Commit created")
        else:
            print(f"   (Maybe already committed: {err.strip()})")
    print()
    
    # Ensure main branch
    print("8. Setting up main branch...")
    code, out, err = run_command("git branch -M main")
    if code == 0:
        print("✅ Branch set to main")
    print()
    
    # Push to GitHub
    print("9. Pushing to GitHub...")
    print(f"   Repository: {github_url}")
    code, out, err = run_command("git push -u origin main")
    
    if code == 0:
        print("✅ Push successful!")
        print()
        print("=" * 60)
        print("SUCCESS! Your code is now on GitHub")
        print("=" * 60)
        print()
        print("Repository URL: " + github_url.replace(".git", ""))
        print()
        print("Next steps:")
        print("1. Go to Render dashboard: https://dashboard.render.com")
        print("2. Create new Web Service")
        print("3. Connect your GitHub repository")
        print("4. Configure build & start commands (see DEPLOYMENT_STEPS.md)")
        print()
        return True
    else:
        print(f"❌ Push failed: {err}")
        print()
        print("Troubleshooting:")
        print("- Check your GitHub credentials")
        print("- Verify repository URL is correct")
        print("- Check if you have push permissions")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
