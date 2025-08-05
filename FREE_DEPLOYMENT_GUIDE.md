# Render.com Deployment Guide

## Step 1: Create GitHub Repository
```bash
git init
git add .
git commit -m "Free Penetration Testing Lab - Badre Alam"
git remote add origin https://github.com/YOUR_USERNAME/pentest-lab-free
git push -u origin main
```

## Step 2: Deploy on Render.com
1. Go to https://render.com
2. Sign up with GitHub (FREE)
3. Click "New Web Service"
4. Connect your GitHub repo
5. Settings:
   - Build Command: pip install -r requirements_web.txt
   - Start Command: python app_web.py
   - Instance Type: FREE
6. Click "Create Web Service"

## Your FREE URL will be:
https://your-app-name.onrender.com

## Features:
- ✅ FREE forever
- ✅ Custom subdomain
- ✅ Automatic deployments
- ✅ HTTPS included
