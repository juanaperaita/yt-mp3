import os
from pathlib import Path

from flask import (
    Flask,
    after_this_request,
    jsonify,
    render_template,
    request,
    send_from_directory,
)

from src.config import (
    APP_DESCRIPTION,
    APP_TITLE,
    DEFAULT_AUDIO_QUALITY,
    DOWNLOAD_DIR,
)
from src.downloader import download_mp3
from src.services.youtube_service import get_video_preview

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

    if not url:
        return jsonify(
            {
                "success": False,
                "message": "YouTube URL is required.",
            }
        ), 400

    if audio_quality not in {"128", "192", "320"}:
        audio_quality = DEFAULT_AUDIO_QUALITY

    result = download_mp3(url=url, audio_quality=audio_quality)

    if not result.success:
        return jsonify(
            {
                "success": False,
                "message": result.message,
            }
        ), 400

    return jsonify(
        {
            "success": True,
            "message": result.message,
            "title": result.title,
            "file_name": result.file_name,
            "download_url": f"/files/{result.file_name}",
        }
    )


@app.route("/files/<path:filename>")
def serve_file(filename: str):
    file_path = Path(DOWNLOAD_DIR) / filename

    if not file_path.is_file():
        return jsonify(
            {
                "success": False,
                "message": "File not found.",
            }
        ), 404

    @after_this_request
    def remove_file(response):
        try:
            if file_path.exists():
                file_path.unlink()
        except Exception as e:  # noqa: BLE001
            app.logger.warning(
                f"Failed to delete temporary file: {file_path}, error: {e}"
            )
        return response

    return send_from_directory(DOWNLOAD_DIR, filename, as_attachment=True)


if __name__ == "__main__":
    host = os.environ.get("HOST", "127.0.0.1")
    port = int(os.environ.get("PORT", "5000"))
    app.run(host=host, port=port, debug=False)
