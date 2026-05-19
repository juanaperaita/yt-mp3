import subprocess
from typing import Iterator

from src.config import ALLOWED_AUDIO_QUALITIES, DEFAULT_AUDIO_QUALITY


def normalize_audio_quality(audio_quality: str) -> str:
    cleaned = str(audio_quality).strip()
    if cleaned not in ALLOWED_AUDIO_QUALITIES:
        return DEFAULT_AUDIO_QUALITY
    return cleaned


def stream_mp3(
    url: str, audio_quality: str = DEFAULT_AUDIO_QUALITY
) -> Iterator[bytes]:
    quality = normalize_audio_quality(audio_quality)

    ydl_proc = subprocess.Popen(
        [
            "yt-dlp",
            "-f",
            "bestaudio",
            "--no-playlist",
            "-o",
            "-",
            "--quiet",
            url,
        ],
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
    )

    ffmpeg_proc = subprocess.Popen(
        [
            "ffmpeg",
            "-i",
            "pipe:0",
            "-vn",
            "-b:a",
            f"{quality}k",
            "-f",
            "mp3",
            "-loglevel",
            "quiet",
            "pipe:1",
        ],
        stdin=ydl_proc.stdout,
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
    )
    assert ydl_proc.stdout is not None
    assert ffmpeg_proc.stdout is not None
    ydl_proc.stdout.close()

    try:
        while chunk := ffmpeg_proc.stdout.read(65536):
            yield chunk
    finally:
        ffmpeg_proc.stdout.close()
        ffmpeg_proc.wait()
        ydl_proc.wait()
