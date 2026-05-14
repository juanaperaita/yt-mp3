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

### Step.2 Install Dependencies

Install the dependencies using following command.
```
pip install requirements.txt
```

## Usage

### Step.3 Activate the Flask Server

After installing all required dependencies, start the Flask server with:
```
python app.py
```

Once the server is running, open your browser and navigate to:
```
http://127.0.0.1:5000
```
The web interface should now be available locally on your machine.

### Step.4 Download your music

After opening the application, you should see the following interface:

![Demo Screenshot](images/Image01.png)

Then paste the YouTube video URL into the input field.

You can select the audio quality from the bottom-left option menu.

After the URL is successfully processed, a preview thumbnail of the video will be displayed as shown below.

![Demo Screenshot](images/Image02.png)

Then you can easily click the `Download MP3` button to download the mp3 file.

If you want to reset the browser, just click the `Reset` button.

## Conclusion

AI assistance was used in this project mainly for frontend UI design and layout optimization.