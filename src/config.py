from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DOWNLOAD_DIR = BASE_DIR / "downloads"

DEFAULT_AUDIO_QUALITY = "192"
ALLOWED_AUDIO_QUALITIES = {"128", "192", "320"}

APP_TITLE = "YouTube to MP3 Downloader"
APP_DESCRIPTION = (
    "Paste a YouTube URL, choose audio quality, "
    "and download it as an MP3 file."
)

DOWNLOAD_DIR.mkdir(parents=True, exist_ok=True)
