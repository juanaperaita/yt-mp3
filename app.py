import os
from urllib.parse import quote

from flask import (
    Flask,
    Response,
    jsonify,
    render_template,
    request,
    stream_with_context,
)

from src.config import (
    APP_DESCRIPTION,
    APP_TITLE,
    DEFAULT_AUDIO_QUALITY,
)
from src.downloader import stream_mp3
from src.services.youtube_service import get_video_preview
from src.validators import is_valid_youtube_url

app = Flask(__name__)


@app.route("/")
def index():
    return render_template(
        "index.html",
        app_title=APP_TITLE,
        app_description=APP_DESCRIPTION,
        default_audio_quality=DEFAULT_AUDIO_QUALITY,
    )


@app.route("/preview", methods=["POST"])
def preview():
    data = request.get_json(silent=True) or {}
    url = (data.get("url") or "").strip()

    if not url:
        return jsonify(
            {
                "success": False,
                "message": "YouTube URL is required.",
            }
        ), 400

    result = get_video_preview(url)

    if not result["success"]:
        return jsonify(result), 400

    return jsonify(result)


@app.route("/download", methods=["POST"])
def download():
    data = request.get_json(silent=True) or {}

    url = (data.get("url") or "").strip()
    audio_quality = (
        data.get("audio_quality") or DEFAULT_AUDIO_QUALITY
    ).strip()
    title = (data.get("title") or "audio").strip()

    if not url:
        return jsonify(
            {
                "success": False,
                "message": "YouTube URL is required.",
            }
        ), 400

    if not is_valid_youtube_url(url):
        return jsonify(
            {
                "success": False,
                "message": "Please paste a valid YouTube URL.",
            }
        ), 400

    if audio_quality not in {"128", "192", "320"}:
        audio_quality = DEFAULT_AUDIO_QUALITY

    safe_title = (
        "".join(c for c in title if c.isalnum() or c in " _-.()").strip()
        or "audio"
    )
    filename = f"{safe_title}.mp3"
    encoded_filename = quote(filename)

    return Response(
        stream_with_context(stream_mp3(url=url, audio_quality=audio_quality)),
        mimetype="audio/mpeg",
        headers={
            "Content-Disposition": (
                f'attachment; filename="{filename}"; '
                f"filename*=UTF-8''{encoded_filename}"
            ),
        },
    )


if __name__ == "__main__":
    host = os.environ.get("HOST", "127.0.0.1")
    port = int(os.environ.get("PORT", "5000"))
    app.run(host=host, port=port, debug=False)
