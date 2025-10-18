# llm_manager.py module for managing interactions with local and cloud-based LLMs for generating lecture notes and flashcards.


import sys
import ollama
import google.generativeai as genai

def generate_notes_ollama(transcript):
    """Generates notes using the local Ollama model."""
    print("Generating lecture notes with local LLM (Ollama)...")
    prompt = f"""
    You are an expert academic assistant. Create structured, easy-to-digest lecture notes from the following transcript.
    Use clear headings, bullet points, and bold important keywords. The output should be well-formatted.
    Transcript: --- {transcript} ---
    """
    try:
        response = ollama.chat(model='llama3', messages=[{'role': 'user', 'content': prompt}])
        return response['message']['content']
    except Exception as e:
        print(f"An error occurred with Ollama: {e}", file=sys.stderr)
        return None

def generate_notes_gemini(transcript):
    """Generates notes using the cloud-based Google Gemini API."""
    print("Generating lecture notes with cloud API (Google Gemini)...")
    prompt = f"""
    You are an expert academic assistant specializing in computer science.
    Your task is to create structured, easy-to-digest lecture notes from the following video transcript.
    Instructions:
    1. Organize the notes by the main topics.
    2. Use clear headings for each topic.
    3. Use bullet points and sub-bullets for key concepts.
    4. Bold important keywords, algorithms, or data structures.
    Transcript: --- {transcript} ---
    """
    try:
        model = genai.GenerativeModel('gemini-1.5-flash')
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        print(f"An error occurred with the Gemini API: {e}", file=sys.stderr)
        return None

def generate_flashcards_ollama(notes):
    """Generates flashcards using the local Ollama model."""
    print("Generating flashcards with local LLM (Ollama)...")
    prompt = f"""
    Based on the following lecture notes, create 15-20 flashcards on each topic.
    Format each strictly as:
    Question: [Your Question Here]
    Answer: [Your Answer Here]
    Notes: --- {notes} ---
    """
    try:
        response = ollama.chat(model='llama3', messages=[{'role': 'user', 'content': prompt}])
        return response['message']['content']
    except Exception as e:
        print(f"An error with Ollama: {e}", file=sys.stderr)
        return None

def generate_flashcards_gemini(notes):
    """Generates flashcards using the cloud-based Google Gemini API."""
    print("Generating flashcards with cloud API (Google Gemini)...")
    prompt = f"""
    Based on the following lecture notes, create a set of 15-20 flashcards to help a student study for an exam.
    Format each flashcard strictly as follows, with a blank line between each:
    Question: [Your Question Here]
    Answer: [Your Answer Here]
    Notes: --- {notes} ---
    """
    try:
        model = genai.GenerativeModel('gemini-1.5-flash')
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        print(f"An error occurred with the Gemini API: {e}", file=sys.stderr)
        return None
