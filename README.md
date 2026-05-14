# YouTube MP3 Downloader

## Introduction

A simple web-based YouTube MP3 downloader built with Flask and Gradio.

This project uses `yt-dlp` for media extraction and FFmpeg for audio conversion, providing an easy-to-use interface for downloading and converting audio content.

## Content

### Frontend

The frontend interface is built using HTML, CSS, and JavaScript to provide a simple and interactive web UI for users.

![HTML](https://img.shields.io/badge/HTML-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS](https://img.shields.io/badge/CSS-1572B6?style=for-the-badge&logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)

---

### Backend

The backend is implemented with Flask in `app.py`, handling request processing, media downloading, and audio conversion logic.

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)

---

### Media Processing

The project uses `yt-dlp` for media extraction and downloading, with FFmpeg handling audio conversion.

![yt-dlp](https://img.shields.io/badge/yt--dlp-FF0000?style=for-the-badge)
![FFmpeg](https://img.shields.io/badge/FFmpeg-007808?style=for-the-badge&logo=ffmpeg&logoColor=white)

## Installation

### Step.1 Clone the Repository

Clone the repository using the command below.
```
git clone https://github.com/liangchatwork/YouTube-MP3-Downloader.git
```

### Step.2 Install FFmpeg

`yt-dlp` requires FFmpeg to convert audio to MP3.

On Debian/Ubuntu:
```
sudo apt install ffmpeg
```

On macOS (Homebrew):
```
brew install ffmpeg
```

On Windows, download a build from https://ffmpeg.org/download.html and make sure `ffmpeg` is on your `PATH`.

### Step.3 Install uv

This project uses ⚡ [uv](https://github.com/astral-sh/uv) ⚡️ from Astral for managing dependencies and the Python environment.

On Linux/macOS:
```
curl -LsSf https://astral.sh/uv/install.sh | sh
```

On Windows (PowerShell):
```
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Other install methods are listed at https://docs.astral.sh/uv/getting-started/installation/.

### Step.4 Install Dependencies

From the project root, sync the environment (this creates `.venv/` and installs everything from `pyproject.toml` / `uv.lock`):
```
uv sync
```

Optionally, install the pre-commit hooks for linting and formatting:
```
uv run pre-commit install
```

To run pre-commit manually on all files:
```
uv run pre-commit run --all-files
```

## Usage

### Step.5 Activate the Flask Server

Start the Flask server with:
```
uv run python app.py
```

Once the server is running, open your browser and navigate to:
```
http://127.0.0.1:5000
```
The web interface should now be available locally on your machine.

### Step.6 Download your music

After opening the application, you should see the following interface:

![Demo Screenshot](images/Image01.png)

Then paste the YouTube video URL into the input field.

You can select the audio quality from the bottom-left option menu.

After the URL is successfully processed, a preview thumbnail of the video will be displayed as shown below.

![Demo Screenshot](images/Image02.png)

Then you can easily click the `Download MP3` button to download the mp3 file.

If you want to reset the browser, just click the `Reset` button.

## Run with Docker

The project ships with a multi-stage `Dockerfile` based on `python:3.12-slim` that installs FFmpeg and uses `uv` to sync dependencies from `uv.lock`. You do **not** need to install Python, `uv`, or FFmpeg on the host — only Docker.

### Step.1 Generate the lock file (only once)

The Dockerfile uses `uv sync --frozen`, so it expects `uv.lock` to exist. From the host (with `uv` installed), run:

```
uv sync
```

This creates `uv.lock`. Commit it alongside `pyproject.toml`.

### Step.2 Launch with Docker Compose

The repo ships a `docker-compose.yml` that builds the image, publishes port `5000` only on `127.0.0.1`, and restarts the container automatically unless you stop it.

Start it in the background:

```
docker compose up -d --build
```

Then open http://127.0.0.1:5000.

Useful commands:

```
docker compose logs -f        # follow logs
docker compose stop           # stop the container (keep it)
docker compose down           # stop and remove the container
docker compose up -d --build  # rebuild after code changes
```

## Expose the app with an ngrok tunnel

If you want to access the app from outside your machine (e.g. from your phone or share it temporarily with someone), you can put it behind an [ngrok](https://ngrok.com/) tunnel.

### Step.1 Install ngrok

On Debian/Ubuntu:

```
curl -sSL https://ngrok-agent.s3.amazonaws.com/ngrok.asc \
  | sudo tee /etc/apt/trusted.gpg.d/ngrok.asc >/dev/null \
  && echo "deb https://ngrok-agent.s3.amazonaws.com buster main" \
  | sudo tee /etc/apt/sources.list.d/ngrok.list \
  && sudo apt update \
  && sudo apt install ngrok
```

Other platforms: see https://ngrok.com/download.

### Step.2 Authenticate (only once)

Grab your authtoken from https://dashboard.ngrok.com/get-started/your-authtoken and register it locally:

```
ngrok config add-authtoken <YOUR_AUTHTOKEN>
```

This writes the token to `~/.config/ngrok/ngrok.yml`, so you only have to do it once per machine.

### Step.3 Launch the tunnel

With the app already running (locally with `uv run python app.py` or via Docker on port 5000), open a second terminal and run:

```
ngrok http 5000
```

ngrok will print a public HTTPS URL (e.g. `https://random-id.ngrok-free.app`) that forwards to your local port `5000`. Share that URL or open it from any device.

Press `Ctrl+C` in the ngrok terminal to close the tunnel.

### Optional: a one-shot script

If you launch this often, save the following as `run.sh` in the project root:

```bash
#!/usr/bin/env bash
set -e
docker start yt-mp3 2>/dev/null || docker run -d -p 5000:5000 --name yt-mp3 yt-mp3
ngrok http 5000
```

Make it executable (`chmod +x run.sh`) and run `./run.sh` whenever you need it. The container is reused across runs; rebuild it with `docker build -t yt-mp3 .` if you change the code.

## Conclusion

AI assistance was used in this project mainly for frontend UI design and layout optimization.
