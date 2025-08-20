---
title: Audio to Text Converter
emoji: 🎵
colorFrom: blue
colorTo: purple
sdk: gradio
app_file: app.py
pinned: false
---

# 🎵 Audio to Text Converter

A Hugging Face Spaces-ready app that converts audio files to text using OpenAI Whisper and Gradio.

## 🚀 Features
- Upload audio files (MP3, WAV, FLAC, M4A, OGG, WEBM)
- Transcribe audio to text using Whisper
- Simple Gradio web interface
- No coding required for users

## 🛠️ Usage
1. **Install requirements**
   ```bash
   pip install -r requirements.txt
   ```
2. **Run the app**
   ```bash
   python app.py
   ```
3. **Open in browser**
   - The app will open automatically, or visit `http://localhost:7860`

## 📁 Files
- `app.py` — Main Gradio app
- `requirements.txt` — Python dependencies
- `README.md` — This file (with Hugging Face metadata)

## 📝 Notes
- First run may take longer as Whisper downloads the model.
- For Hugging Face Spaces, just upload these three files.

---
