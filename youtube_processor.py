# youtube_processor.py module of code for processing YouTube videos.  

import os
import sys
import whisper
from pytubefix import YouTube

def download_audio(url):
    """
    Downloads the audio from a YouTube video.
    Returns the file path of the downloaded audio file, or None on failure.
    """
    try:
        print("Connecting to YouTube...")
        yt = YouTube(url)
        audio_stream = yt.streams.filter(only_audio=True).first()
        print(f"Downloading audio for: '{yt.title}'...")
        output_file = audio_stream.download(filename='temp_audio.mp4')
        print("Download complete!")
        return output_file
    except Exception as e:
        print(f"An error occurred during YouTube download: {e}", file=sys.stderr)
        return None

def transcribe_audio(file_path):
    """
    Transcribes an audio file using the OpenAI Whisper model (PyTorch-based).
    Returns the transcribed text, or None on failure.
    """
    if not file_path or not os.path.exists(file_path):
        print("Error: Audio file path is invalid or does not exist.", file=sys.stderr)
        return None
        
    try:
        print("Loading Whisper model (this may take a moment)...")
        model = whisper.load_model("base") 
        print("Transcribing audio... (this can be slow for long videos)")
        result = model.transcribe(file_path, fp16=False)
        print("Transcription complete!")
        return result["text"]
    except Exception as e:
        print(f"An error occurred during transcription: {e}", file=sys.stderr)
        return None
    finally:
        if file_path and os.path.exists(file_path):
            os.remove(file_path)
            print(f"Cleaned up temporary audio file: {file_path}")