# Quick Start Guide

## ✅ Setup Checklist

### 1. FFmpeg Installation Complete
FFmpeg has been installed using winget. 

**⚠️ IMPORTANT:** You must **restart your PowerShell terminal** for the PATH changes to take effect.

To verify FFmpeg is working after restart:
```powershell
ffmpeg -version
```

### 2. Test the App Locally

After restarting your terminal:

```powershell
cd "d:\2025\utube download"
.\venv\Scripts\Activate.ps1
streamlit run app.py
```

Then open http://localhost:8501 in your browser and try downloading a short YouTube video as MP3.

### 3. Recommended Test Video
Try this short video (30 seconds):
```
https://www.youtube.com/watch?v=jNQXAC9IVRw
```

---

## 📦 Files Created

- `app.py` - Main Streamlit application (MP3-only downloader)
- `requirements.txt` - Python dependencies (streamlit, yt-dlp)
- `README.md` - Full documentation with local setup
- `DEPLOYMENT.md` - Deployment guide for various platforms
- `Dockerfile` - Docker container definition
- `.gitignore` - Git ignore rules
- `venv/` - Virtual environment (excluded from git)

---

## 🚀 Deploy to Streamlit Cloud (FREE)

1. **Create GitHub repo and push:**
   ```powershell
   git init
   git add .
   git commit -m "YouTube MP3 Downloader"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
   git push -u origin main
   ```

2. **Deploy:**
   - Visit https://streamlit.io/cloud
   - Sign in with GitHub
   - Click "New app"
   - Select your repo → main branch → app.py
   - Click "Deploy"

**Done!** FFmpeg is pre-installed on Streamlit Cloud.

---

## 🔧 Troubleshooting

### "FFmpeg not found" error after installation
- Close ALL PowerShell windows
- Open a NEW PowerShell window
- Run: `ffmpeg -version` to verify

### "Module not found" errors
```powershell
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### Port 8501 already in use
```powershell
streamlit run app.py --server.port 8502
```
