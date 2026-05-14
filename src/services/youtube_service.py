from typing import Any, Dict

import yt_dlp


def _format_duration(seconds: int | None) -> str:
    if not seconds or seconds < 0:
        return "Unknown"

    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    secs = seconds % 60

    if hours > 0:
        return f"{hours}:{minutes:02d}:{secs:02d}"
    return f"{minutes}:{secs:02d}"


def get_video_preview(url: str) -> Dict[str, Any]:
    ydl_opts = {
        "quiet": True,
        "no_warnings": True,
        "skip_download": True,
        "extract_flat": False,
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)

        if not info:
            return {
                "success": False,
                "message": "Unable to fetch video information.",
            }

        if info.get("_type") == "playlist":
            entries = info.get("entries") or []
            if not entries:
                return {
                    "success": False,
                    "message": "Playlist is empty or unavailable.",
                }

            first_video = next((entry for entry in entries if entry), None)
            if not first_video:
                return {
                    "success": False,
                    "message": "Unable to fetch playlist preview.",
                }

            return {
                "success": True,
                "is_playlist": True,
                "title": info.get("title") or "Untitled Playlist",
                "thumbnail": first_video.get("thumbnail") or "",
                "uploader": info.get("uploader")
                or info.get("channel")
                or "Unknown channel",
                "duration": _format_duration(first_video.get("duration")),
                "video_count": len(entries),
                "message": "Preview loaded successfully.",
            }

        return {
            "success": True,
            "is_playlist": False,
            "title": info.get("title") or "Untitled Video",
            "thumbnail": info.get("thumbnail") or "",
            "uploader": info.get("uploader")
            or info.get("channel")
            or "Unknown channel",
            "duration": _format_duration(info.get("duration")),
            "video_count": 1,
            "message": "Preview loaded successfully.",
        }

    except Exception as e:  # noqa: BLE001
        return {
            "success": False,
            "message": f"Failed to load preview: {e!s}",
        }
