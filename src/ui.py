import gradio as gr

from src.config import APP_DESCRIPTION, APP_TITLE, DEFAULT_AUDIO_QUALITY
from src.downloader import download_mp3

QUALITY_OPTIONS = ["128", "192", "320"]


def handle_download(url: str, audio_quality: str):
    result = download_mp3(url=url, audio_quality=audio_quality)

    if result.success:
        return result.message, result.file_path

    return result.message, None


def create_app():
    custom_css = """
    .app-container {
        max-width: 820px;
        margin: 0 auto;
        padding-top: 24px;
        padding-bottom: 40px;
    }

    .hero {
        text-align: center;
        margin-bottom: 20px;
    }

    .hero h1 {
        font-size: 2.2rem;
        margin-bottom: 8px;
    }

    .hero p {
        color: #666;
        font-size: 1rem;
    }

    .panel {
        border: 1px solid #e5e7eb;
        border-radius: 18px;
        padding: 20px;
        background: white;
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.04);
    }

    .footer-note {
        text-align: center;
        color: #888;
        font-size: 0.9rem;
        margin-top: 10px;
    }
    """

    with gr.Blocks(
        title=APP_TITLE, theme=gr.themes.Soft(), css=custom_css
    ) as app:
        with gr.Column(elem_classes="app-container"):
            gr.HTML(
                f"""
                <div class="hero">
                    <h1>{APP_TITLE}</h1>
                    <p>{APP_DESCRIPTION}</p>
                </div>
                """
            )

            with gr.Group(elem_classes="panel"):
                url_input = gr.Textbox(
                    label="YouTube URL",
                    placeholder="https://www.youtube.com/watch?v=...",
                    lines=1,
                )

                quality_dropdown = gr.Dropdown(
                    label="Audio Quality",
                    choices=QUALITY_OPTIONS,
                    value=DEFAULT_AUDIO_QUALITY,
                    interactive=True,
                )

                download_button = gr.Button("Download MP3", variant="primary")

            status_output = gr.Textbox(
                label="Status",
                interactive=False,
                lines=2,
            )

            file_output = gr.File(label="Downloaded File")

            gr.HTML(
                """
                <div class="footer-note">
                    Built with Python, Gradio, and yt-dlp
                </div>
                """
            )

        download_button.click(
            fn=handle_download,
            inputs=[url_input, quality_dropdown],
            outputs=[status_output, file_output],
        )

    return app
