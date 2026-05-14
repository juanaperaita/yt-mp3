import glob
import os
from dataclasses import dataclass
from typing import Optional

from yt_dlp import YoutubeDL

from src.config import ALLOWED_AUDIO_QUALITIES, DEFAULT_AUDIO_QUALITY, DOWNLOAD_DIR
from src.validators import is_valid_youtube_url


@dataclass
class DownloadResult:
    success: bool
    message: str
    file_path: Optional[str] = None
    file_name: Optional[str] = None
    title: Optional[str] = None


def _get_existing_mp3_files() -> set[str]:
    pattern = os.path.join(DOWNLOAD_DIR, "*.mp3")
    return set(glob.glob(pattern))


def _find_newest_mp3_file(before_files: set[str]) -> Optional[str]:
    after_files = _get_existing_mp3_files()
    new_files = list(after_files - before_files)

    if new_files:
        return max(new_files, key=os.path.getmtime)

    all_files = list(after_files)
    if not all_files:
        return None

    return max(all_files, key=os.path.getmtime)


def normalize_audio_quality(audio_quality: str) -> str:
    cleaned = str(audio_quality).strip()
    if cleaned not in ALLOWED_AUDIO_QUALITIES:
        return DEFAULT_AUDIO_QUALITY
    return cleaned


def build_ydl_options(audio_quality: str = DEFAULT_AUDIO_QUALITY) -> dict:
    quality = normalize_audio_quality(audio_quality)

    return {
        "format": "bestaudio/best",
        "outtmpl": os.path.join(DOWNLOAD_DIR, "%(title)s.%(ext)s"),
        "noplaylist": True,
        # 如果你想直接指定 ffmpeg 路徑，可以取消下面註解
        # "ffmpeg_location": "C:/ffmpeg/bin",
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": quality,
            }
        ],
        "quiet": True,
        "no_warnings": True,
    }


def download_mp3(url: str, audio_quality: str = DEFAULT_AUDIO_QUALITY) -> DownloadResult:
    cleaned_url = url.strip()

    if not is_valid_youtube_url(cleaned_url):
        return DownloadResult(
            success=False,
            message="Please paste a valid YouTube URL."
        )

    before_files = _get_existing_mp3_files()
    ydl_opts = build_ydl_options(audio_quality=audio_quality)

    try:
        with YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(cleaned_url, download=True)
            title = info.get("title", "Unknown Title")

        file_path = _find_newest_mp3_file(before_files)

        if not file_path:
            return DownloadResult(
                success=False,
                message="Download failed: no MP3 file found.",
                title=title,
            )

        file_name = os.path.basename(file_path)

        return DownloadResult(
            success=True,
            message=f"Downloaded successfully: {title} ({normalize_audio_quality(audio_quality)} kbps)",
            file_path=file_path,
            file_name=file_name,
            title=title,
        )

    except Exception as error:
        return DownloadResult(
            success=False,
            message=f"Error: {str(error)}"
        )