# Deployment Guide for "rohan stinky" Snake Game

## 🧪 Testing Locally

1. **Install dependencies** (if not already done):
   ```bash
   pip3 install -r requirements.txt
   ```

2. **Run the Flask server**:
   ```bash
   python3 main.py
   ```

3. **Open your browser** and go to:
   ```
   http://localhost:5000
   ```

4. **Test the game**:
   - You should see the "🐍 rohan stinky 🐍" title
   - The game canvas should show your brother's images as pellets
   - Use arrow keys or WASD to play
   - Test the upload page at: `http://localhost:5000/upload`
   - Default admin code is: `let-me-in` (unless you set ADMIN_CODE env variable)

5. **Stop the server**: Press `Ctrl+C` in the terminal

---

## 📦 Step-by-Step GitHub Setup

### Step 1: Initialize Git Repository
```bash
cd /Users/taj/Documents/rohan-snake-flask
git init
```

### Step 2: Add All Files
```bash
git add .
```

### Step 3: Create Initial Commit
```bash
git commit -m "Initial commit: rohan stinky snake game"
```

### Step 4: Create GitHub Repository
1. Go to [github.com](https://github.com) and sign in
2. Click the **"+"** icon in the top right → **"New repository"**
3. Repository name: `rohan-snake-flask` (or any name you prefer)
4. Description: "Snake game with funny JPEGs of my brother"
5. Choose **Public** or **Private** (Public is free)
6. **DO NOT** check "Initialize with README" (we already have files)
7. Click **"Create repository"**

### Step 5: Connect and Push to GitHub
GitHub will show you commands. Use these:
```bash
git remote add origin https://github.com/YOUR_USERNAME/rohan-snake-flask.git
git branch -M main
git push -u origin main
```
*(Replace `YOUR_USERNAME` with your actual GitHub username)*

---

## 🚀 Step-by-Step Render Deployment

### Step 1: Create Render Account
1. Go to [render.com](https://render.com)
2. Click **"Get Started for Free"**
3. Sign up with GitHub (recommended - makes deployment easier)

### Step 2: Create New Web Service
1. Once logged in, click **"New +"** button (top right)
2. Select **"Web Service"**

### Step 3: Connect GitHub Repository
1. Click **"Connect GitHub"** (if not already connected)
2. Authorize Render to access your repositories
3. Find and select your `rohan-snake-flask` repository
4. Click **"Connect"**

### Step 4: Configure Web Service
Render should auto-detect settings, but verify:

- **Name**: `rohan-stinky-snake` (or any name)
- **Region**: Choose closest to you (e.g., `Oregon (US West)`)
- **Branch**: `main`
- **Root Directory**: (leave empty)
- **Environment**: `Python 3`
- **Build Command**: `pip install -r requirements.txt`
- **Start Command**: `gunicorn main:app`

### Step 5: Add Environment Variables (Optional but Recommended)
Click **"Advanced"** → **"Add Environment Variable"**:

1. **ADMIN_CODE**:
   - Key: `ADMIN_CODE`
   - Value: `your-secret-code-here` (choose something secure)
   
2. **FLASK_SECRET**:
   - Key: `FLASK_SECRET`
   - Value: `your-random-secret-key-here` (use a long random string)

### Step 6: Deploy
1. Scroll down and click **"Create Web Service"**
2. Render will start building your app (takes 2-5 minutes)
3. Watch the build logs - you should see:
   - Installing dependencies
   - Building successfully
   - Starting gunicorn

### Step 7: Access Your Live Website
1. Once deployment completes, you'll see a URL like:
   ```
   https://rohan-stinky-snake.onrender.com
   ```
2. Click the URL to open your live game!
3. Share this URL with friends to play

---

## 🔧 Troubleshooting

### Images Not Showing?
- Make sure all images in `static/uploads/` are committed to git
- Check that files are actually pushed to GitHub

### Build Fails on Render?
- Check build logs for errors
- Ensure `requirements.txt` has all dependencies
- Verify `Procfile` is correct

### Upload Page Not Working?
- Check that `ADMIN_CODE` environment variable is set on Render
- Use the admin code you set in environment variables

### App Crashes on Render?
- Check logs in Render dashboard
- Ensure `static/uploads/` directory exists (it should be created automatically)

---

## 📝 Notes

- Render free tier spins down after 15 minutes of inactivity (wakes up on next request)
- First request after spin-down may take 30-60 seconds
- For production, consider upgrading to paid tier for always-on service
- Images are stored in the filesystem (Render's free tier supports this)
- For persistent storage across deployments, consider using cloud storage (S3, etc.)

---

## 🎮 Enjoy Your Game!

Your "rohan stinky" snake game is now live and ready to share! 🐍

