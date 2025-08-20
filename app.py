import gradio as gr
import whisper
import tempfile
import os

model = whisper.load_model("base")

def transcribe(audio):
    if audio is None:
        return "Please upload an audio file.", None
    result = model.transcribe(audio)
    transcript = result["text"]
    # Save transcript to a temporary file
    with tempfile.NamedTemporaryFile(delete=False, suffix=".txt", mode="w", encoding="utf-8") as f:
        f.write(transcript)
        temp_path = f.name
    return transcript, temp_path

iface = gr.Interface(
    fn=transcribe,
    inputs=gr.Audio(type="filepath", label="Upload Audio File"),
    outputs=[
        gr.Textbox(label="Transcription", lines=10),
        gr.File(label="Download Transcript as .txt")
    ],
    title="🎵 Audio to Text Converter",
    description="Upload an audio file and get AI-powered transcription using OpenAI Whisper. Download the transcript as a text file."
)

if __name__ == "__main__":
    iface.launch()
