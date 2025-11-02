# YouTube MP3 Downloader (Streamlit)

Simple Streamlit app to download audio from a YouTube video and convert it to MP3.

## Requirements
- Python 3.8+
- FFmpeg installed and available on PATH (required for mp3 conversion)

## Local Setup

### 1. Install FFmpeg (Windows)

Using Windows Package Manager (winget):
```powershell
winget install --id=Gyan.FFmpeg -e
```

**Important:** After installation, **restart your PowerShell terminal** for the PATH changes to take effect.

Alternatively, manually download from:
- https://ffmpeg.org/
- https://github.com/GyanD/codexffmpeg/releases

Then add the `bin` folder to your system PATH.

### 2. Create Virtual Environment

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Run the App

```powershell
streamlit run app.py
```

Open your browser to http://localhost:8501

## Vercel Deployment

**Important Note:** Streamlit apps are **not directly supported** on Vercel's serverless platform. Vercel is designed for stateless request-response apps (Flask, FastAPI, Next.js), while Streamlit requires a persistent WebSocket connection.

### Recommended Alternatives for Deployment:

1. **Streamlit Community Cloud** (Free, easiest):
   - Visit https://streamlit.io/cloud
   - Connect your GitHub repo
   - Deploy with one click
   - FFmpeg is pre-installed

2. **Railway** (Free tier available):
   - Visit https://railway.app/
   - Connect GitHub repo
   - Add FFmpeg buildpack or use Docker

3. **Heroku** (with FFmpeg buildpack):
   - Use the `heroku/python` buildpack
   - Add FFmpeg buildpack: https://github.com/jonathanong/heroku-buildpack-ffmpeg-latest

4. **DigitalOcean App Platform** or **Google Cloud Run**:
   - Use Docker container with FFmpeg included

### Docker Deployment (Recommended for Production)

Create a `Dockerfile`:
```dockerfile
FROM python:3.11-slim

RUN apt-get update && apt-get install -y ffmpeg && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

## Notes
- The app uses `yt-dlp` to fetch audio and `ffmpeg` to convert it to MP3
- Downloads are performed in a temporary directory and cleaned up automatically
- The resulting MP3 is provided to the browser as a download response

## Future
- Support for video downloads will be added later
