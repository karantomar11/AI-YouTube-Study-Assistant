# app.py module for the AI YouTube Study Assistant, integrating video processing, transcription, and LLM-based note generation.
# This script manages the entire workflow from downloading a YouTube video to generating study materials.
# It uses local and cloud-based LLMs to adapt to video complexity, ensuring efficient processing
# and high-quality output.
## This file is part of the AI YouTube Study Assistant project, which provides an intelligent way to
# study YouTube videos by generating lecture notes and flashcards using advanced language models.

import os
import re
import sys
import google.generativeai as genai
from pytubefix import YouTube
from docx import Document
from dotenv import load_dotenv

# Import our other modules
from youtube_processor import download_audio, transcribe_audio
from llm_handler import (
    generate_notes_ollama, generate_flashcards_ollama,
    generate_notes_gemini, generate_flashcards_gemini
)

# --- Global Configuration ---
# Define our complexity threshold in seconds (e.g., 45 minutes)
COMPLEXITY_THRESHOLD_SECONDS = 45 * 60 

def save_text_file(filename, content, directory):
    """Saves content to a .txt or .md file inside a specific directory."""
    os.makedirs(directory, exist_ok=True)
    file_path = os.path.join(directory, filename)
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Successfully saved to {file_path}")

def save_as_docx(filename, content, directory):
    """Saves content as a .docx file inside a specific directory."""
    os.makedirs(directory, exist_ok=True)
    file_path = os.path.join(directory, filename)
    document = Document()
    document.add_heading('AI-Generated Lecture Notes', 0)
    for line in content.split('\n'):
        document.add_paragraph(line)
    document.save(file_path)
    print(f"Successfully saved to {file_path}")

def main():
    """
    The main function to run the entire YouTube study agent pipeline.
    """
    # Load API Key from .env file
    load_dotenv()
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

    print("--- AI YouTube Study Assistant (Smart Hybrid Version) ---")
    youtube_url = input("Please enter the YouTube video URL: ")
    
    try:
        yt = YouTube(youtube_url)
        video_title = yt.title
        video_length = yt.length
        print(f"Video detected: '{video_title}' ({video_length // 60} minutes long).")
    except Exception as e:
        print(f"Could not fetch video details. Error: {e}", file=sys.stderr)
        return

    # Sanitize the video title to create a valid folder name
    sanitized_title = re.sub(r'[\\/*?:"<>|]', "", video_title).strip()
    output_directory = os.path.join(os.getcwd(), sanitized_title)

    # --- Smart Model Switching Logic ---
    if video_length <= COMPLEXITY_THRESHOLD_SECONDS:
        print("\nVideo is under 45 minutes. Using fast and free local model (Ollama).")
        note_generator = generate_notes_ollama
        flashcard_generator = generate_flashcards_ollama
    else:
        print("\nVideo is over 45 minutes. Using powerful cloud API (Google Gemini) for best results.")
        if not GEMINI_API_KEY:
            print("Error: GEMINI_API_KEY not found for long video. Please check your .env file.", file=sys.stderr)
            return
        genai.configure(api_key=GEMINI_API_KEY)
        note_generator = generate_notes_gemini
        flashcard_generator = generate_flashcards_gemini
    
    # --- Main Execution Pipeline ---
    audio_file = download_audio(youtube_url)
    transcript = transcribe_audio(audio_file)
    
    if transcript:
        save_text_file("transcript.txt", transcript, output_directory)
        notes = note_generator(transcript)
        
        if notes:
            save_as_docx("lecture_notes.docx", notes, output_directory)
            flashcards = flashcard_generator(notes)
            if flashcards:
                save_text_file("flashcards.md", flashcards, output_directory)

    print(f"\n--- All tasks complete! ---")
    print(f"Check the new folder '{sanitized_title}' for your study materials.")

if __name__ == "__main__":
    main()
