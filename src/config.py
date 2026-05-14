import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOWNLOAD_DIR = os.path.join(BASE_DIR, "downloads")

DEFAULT_AUDIO_QUALITY = "192"
ALLOWED_AUDIO_QUALITIES = {"128", "192", "320"}

APP_TITLE = "YouTube to MP3 Downloader"
APP_DESCRIPTION = "Paste a YouTube URL, choose audio quality, and download it as an MP3 file."

os.makedirs(DOWNLOAD_DIR, exist_ok=True)