import streamlit as st
from yt_dlp import YoutubeDL
import tempfile
import os
import shutil


st.set_page_config(page_title="YouTube MP3 Downloader", layout="centered")
st.title("YouTube MP3 Downloader")

st.markdown(
    "Paste a YouTube video URL below and click **Download MP3**. The app will download the audio and convert it to MP3 (192 kbps)."
)

url = st.text_input("YouTube video URL", placeholder="https://www.youtube.com/watch?v=...")

# Verify ffmpeg availability (required for mp3 conversion)
has_ffmpeg = shutil.which("ffmpeg") is not None
if not has_ffmpeg:
    st.error(
        "FFmpeg not found on PATH — MP3 conversion requires FFmpeg. Please install FFmpeg and make sure it's on your PATH."
    )


def download_audio_as_mp3(video_url: str) -> tuple:
    """Download the best audio and convert to mp3. Returns (filename, bytes).

    Raises Exception on failure.
    """
    tmpdir = tempfile.mkdtemp(prefix="yt_audio_")
    try:
        outtmpl = os.path.join(tmpdir, "%(id)s.%(ext)s")
        ydl_opts = {
            "format": "bestaudio/best",
            "outtmpl": outtmpl,
            "noplaylist": True,
            "quiet": True,
            "no_warnings": True,
            "postprocessors": [
                {
                    "key": "FFmpegExtractAudio",
                    "preferredcodec": "mp3",
                    "preferredquality": "192",
                }
            ],
        }

        with YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(video_url, download=True)

        # After download, find mp3 file
        files = [os.path.join(tmpdir, f) for f in os.listdir(tmpdir) if os.path.isfile(os.path.join(tmpdir, f))]
        if not files:
            raise RuntimeError("No files found after download")

        # Prefer .mp3 file if present
        mp3_files = [f for f in files if f.lower().endswith(".mp3")]
        audio_file = mp3_files[0] if mp3_files else max(files, key=os.path.getsize)

        with open(audio_file, "rb") as fh:
            data = fh.read()

        filename = os.path.basename(audio_file)
        return filename, data
    finally:
        # cleanup temporary files
        try:
            shutil.rmtree(tmpdir)
        except Exception:
            pass


if st.button("Download MP3"):
    if not url:
        st.error("Please enter a YouTube URL.")
    elif not has_ffmpeg:
        st.error("FFmpeg is required for MP3 conversion. Install FFmpeg and restart the app.")
    else:
        with st.spinner("Downloading and converting — please wait..."):
            try:
                fname, audio_bytes = download_audio_as_mp3(url)
                st.success("Ready — click to download")
                st.download_button("Download MP3", data=audio_bytes, file_name=fname, mime="audio/mpeg")
                st.markdown("---")
                st.write("Downloaded file:")
                st.code(fname)
                st.write(f"Size: {len(audio_bytes) // 1024} KB")
            except Exception as e:
                st.error(f"Download failed: {e}")


st.markdown(
    "\n---\nNote: This app requires `ffmpeg` to be installed and available on your system PATH for MP3 conversion. On Windows you can install it from https://ffmpeg.org/ and add the `bin` folder to PATH."
)
