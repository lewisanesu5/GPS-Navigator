#!/bin/bash
# Lewis Navigator - GitHub Deployment Script
# Run these commands in PowerShell in your project directory

# ===================================
# STEP 1: Configure Git (One-time)
# ===================================
# Uncomment and run if not already configured:
# git config --global user.email "your-email@example.com"
# git config --global user.name "Your Name"

# ===================================
# STEP 2: Initialize Git Repo
# ===================================
cd c:\Users\Dylan\Desktop\NAVIGATOR
git init

# ===================================
# STEP 3: Add All Files
# ===================================
git add .

# ===================================
# STEP 4: Create Initial Commit
# ===================================
git commit -m "Lewis Navigator: Complete PWA with voice commands, analytics, and offline support

Features:
- 16 voice commands (Route, Info, City, Action)
- Trip history and analytics dashboard
- Social sharing (Twitter, Facebook, WhatsApp)
- 3D route visualization
- PWA with offline support
- Service Worker for caching
- Mobile responsive design
- 5 API endpoints (Weather, Traffic, Fuel, Tolls, Emissions)
- CSV export functionality
- Favorite routes system
- Cost and CO2 emission tracking

Backend: Flask with Python 3.13
Frontend: Vanilla JavaScript, 2,429 lines of HTML/CSS/JS
Deployment: Render with gunicorn"

# ===================================
# STEP 5: Add GitHub Remote
# ===================================
# REPLACE YOUR_USERNAME with your actual GitHub username
git remote add origin https://github.com/YOUR_USERNAME/lewis-navigator.git

# ===================================
# STEP 6: Rename to Main Branch
# ===================================
git branch -M main

# ===================================
# STEP 7: Push to GitHub
# ===================================
git push -u origin main

# ===================================
# DONE!
# ===================================
# Your code is now on GitHub!
# 
# Next steps:
# 1. Go to Render dashboard (https://dashboard.render.com)
# 2. Connect your GitHub account
# 3. Create new Web Service
# 4. Select lewis-navigator repo
# 5. Configure:
#    - Build: pip install -r requirements.txt
#    - Start: gunicorn web_frontend:app --bind 0.0.0.0:$PORT
# 6. Deploy and get your live URL!
# 
# Note: Every push to main branch automatically redeploys!
