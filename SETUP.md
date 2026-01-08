# Git Setup Guide

Your LeetCode project has been initialized with Git! Here's how to connect it to a remote repository.

## Current Status

✅ Git repository initialized
✅ Initial commit created
✅ All files tracked

## Connect to GitHub (or other remote)

### Option 1: Create a new repository on GitHub

1. Go to [GitHub](https://github.com) and create a new repository
2. **Don't** initialize it with a README (you already have one)
3. Copy the repository URL (e.g., `https://github.com/yourusername/leetcode.git`)

### Option 2: Connect to existing remote

Run these commands in your terminal:

```bash
cd ~/Documents/coding/leetcode

# Add remote repository (replace with your actual URL)
git remote add origin https://github.com/yourusername/leetcode.git

# Push to remote
git branch -M main
git push -u origin main
```

## Daily Workflow

### Adding a new problem solution:

```bash
# 1. Create your solution file in the appropriate folder
#    e.g., problems/easy/123_new_problem.py

# 2. Stage the file
git add problems/easy/123_new_problem.py

# 3. Commit with a descriptive message
git commit -m "Add solution for Problem 123: New Problem"

# 4. Push to remote
git push
```

### Updating progress in README:

```bash
# 1. Edit README.md to mark problems as completed

# 2. Stage and commit
git add README.md
git commit -m "Update progress: completed Problem 123"
git push
```

## Useful Git Commands

```bash
# Check status
git status

# View commit history
git log --oneline

# View differences
git diff

# Create a new branch for experimenting
git checkout -b feature/new-algorithm

# Switch back to main
git checkout main
```

## Configure Git (if needed)

If you want to set your name and email for commits:

```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```
