# Deployment Guide for YouTube MP3 Downloader

## Streamlit Community Cloud (Recommended - FREE)

This is the easiest and free way to deploy your Streamlit app with FFmpeg support.

### Steps:

1. **Push to GitHub:**
   ```powershell
   git init
   git add .
   git commit -m "Initial commit - YouTube MP3 Downloader"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
   git push -u origin main
   ```

2. **Deploy on Streamlit Cloud:**
   - Go to https://streamlit.io/cloud
   - Sign in with GitHub
   - Click "New app"
   - Select your repository
   - Choose the branch (main)
   - Set main file path: `app.py`
   - Click "Deploy"

**Note:** FFmpeg is pre-installed on Streamlit Cloud, so no extra configuration needed!

---

## Railway Deployment (FREE tier available)

1. **Create `railway.toml`:**
   ```toml
   [build]
   builder = "NIXPACKS"
   
   [deploy]
   startCommand = "streamlit run app.py --server.port $PORT --server.address 0.0.0.0"
   ```

2. **Deploy:**
   - Go to https://railway.app/
   - Click "Start a New Project"
   - Select "Deploy from GitHub repo"
   - Railway will auto-detect Python and install FFmpeg

---

## Docker Deployment

1. **Build the image:**
   ```powershell
   docker build -t youtube-mp3-downloader .
   ```

2. **Run locally:**
   ```powershell
   docker run -p 8501:8501 youtube-mp3-downloader
   ```

3. **Deploy to Cloud:**
   - Push to Docker Hub:
     ```powershell
     docker tag youtube-mp3-downloader YOUR_DOCKERHUB_USERNAME/youtube-mp3-downloader
     docker push YOUR_DOCKERHUB_USERNAME/youtube-mp3-downloader
     ```
   - Then deploy on: DigitalOcean App Platform, Google Cloud Run, or AWS ECS

---

## Heroku Deployment

**Note:** Heroku's free tier has been discontinued. This requires a paid plan.

1. **Create `Procfile`:**
   ```
   web: streamlit run app.py --server.port=$PORT --server.address=0.0.0.0
   ```

2. **Create `setup.sh`:**
   ```bash
   mkdir -p ~/.streamlit/
   echo "\
   [server]\n\
   headless = true\n\
   port = $PORT\n\
   enableCORSProtection = false\n\
   " > ~/.streamlit/config.toml
   ```

3. **Add FFmpeg buildpack:**
   ```bash
   heroku buildpacks:add --index 1 https://github.com/jonathanong/heroku-buildpack-ffmpeg-latest.git
   heroku buildpacks:add --index 2 heroku/python
   ```

---

## Why NOT Vercel?

Vercel is optimized for **serverless functions** (stateless HTTP request/response). Streamlit requires:
- **Persistent WebSocket connections**
- **Long-running processes**
- **Stateful sessions**

These are not supported by Vercel's architecture. Use Streamlit Cloud instead (it's free and purpose-built for Streamlit apps).
