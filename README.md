
# AI YouTube Study Assistant

An intelligent Python agent that transforms YouTube videos into comprehensive study materials. This system automatically downloads, transcribes, and generates structured lecture notes and flashcards using a **smart hybrid AI model** that optimizes for both cost and performance.

---

## 🎯 Overview

Converting educational YouTube content into actionable study materials shouldn't require manual effort. This project automates the entire pipeline—from video download to AI-powered content generation—creating organized, editable study resources with a single command.

The system intelligently routes processing: **shorter videos use a fast, free local LLM (Ollama)**, while **longer or more complex content leverages the powerful Google Gemini API**, ensuring optimal cost-efficiency and quality.

---

## ✨ Key Features

- **One-Command Automation** — Transform any YouTube video into `.docx` notes, `.md` flashcards, and `.txt` transcripts instantly
- **Smart Hybrid AI Architecture** — Automatically switches between local Ollama (Llama 3) and cloud-based Gemini API based on video length (45-minute threshold)
- **Organized Output Management** — Creates dedicated folders for each video, keeping study materials neatly structured
- **Editable Formats** — Generates lecture notes directly into `.docx` files for easy editing and annotation
- **Modular Codebase** — Clean, maintainable architecture makes extending functionality straightforward
- **Cost-Optimized** — Prioritizes free local processing, only using API credits when necessary
- **Privacy-First Design** — Local processing with Ollama keeps your data private

---

## 🏗️ Tech Stack

### **Core Technologies**
- **Language**: Python 3.11
- **YouTube Integration**: `pytubefix` — Video downloading and metadata extraction
- **Audio Transcription**: `openai-whisper` (PyTorch-based) — High-quality speech-to-text
- **Local LLM**: Ollama with Llama 3 model — Privacy-focused, offline AI processing
- **Cloud LLM**: Google Gemini API (`gemini-1.5-flash`) — Advanced content generation
- **Document Generation**: `python-docx` — Structured Word document creation
- **Environment Management**: `venv`, `python-dotenv` — Secure configuration handling
- **System Dependencies**: `ffmpeg` (via Homebrew on macOS) — Audio processing

---

## 🚀 Setup & Installation (macOS)

### **Prerequisites**

#### **1. Install Homebrew** (if not already installed)
```
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

#### **2. Install System Dependencies**
```
brew install python@3.11
brew install ffmpeg
```

---

### **Project Setup**

#### **Step 1: Clone the Repository**
```
git clone https://github.com/karantomar11/AI-YouTube-Study-Assistant.git
cd AI-YouTube-Study-Assistant
```

#### **Step 2: Create Virtual Environment**
```
python3.11 -m venv venv
source venv/bin/activate
```

#### **Step 3: Install Python Dependencies**
```
pip install -r requirements.txt
```

---

### **AI Model Configuration**

#### **1. Setup Ollama (Local Model)**
1. Download and install the **Ollama macOS app** from [ollama.com](https://ollama.com/download)
2. Pull the Llama 3 model:
```
ollama pull llama3
```

#### **2. Setup Google Gemini (Cloud Model)**
1. Create an API key at [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Create a `.env` file in the project root:
```
touch .env
```
3. Add your API key to the `.env` file:
```
GEMINI_API_KEY="YOUR_API_KEY_HERE"
```

---

## 📖 Usage

Once setup is complete, running the assistant is simple:

#### **Step 1: Activate Virtual Environment**
```
source venv/bin/activate
```

#### **Step 2: Run the Application**
```
python app.py
```

#### **Step 3: Input YouTube URL**
When prompted, paste the full YouTube video URL and press Enter.

```
Enter YouTube URL: https://www.youtube.com/watch?v=example
```

#### **Step 4: Access Your Study Materials**
The agent will process the video and save all generated files in a dedicated folder named after the video's title:

```
Output/
└── Video_Title/
    ├── lecture_notes.docx
    ├── flashcards.md
    └── transcript.txt
```

---

## 🧩 How It Works

### **Workflow Pipeline**

1. **Video Download** — `pytubefix` fetches the YouTube video and extracts audio
2. **Audio Transcription** — `openai-whisper` converts speech to text with high accuracy
3. **AI Model Selection** — System analyzes video length:
   - **Videos ≤ 45 minutes** → Ollama (Llama 3) for fast, free processing
   - **Videos > 45 minutes** → Google Gemini API for advanced understanding
4. **Content Generation** — AI generates structured lecture notes and flashcards
5. **Document Creation** — Outputs saved as `.docx`, `.md`, and `.txt` formats
6. **Organization** — All materials stored in video-specific folders

---

## 🛠️ Project Structure

```
AI-YouTube-Study-Assistant/
├── app.py                  # Main application entry point
├── llm_handler.py          # AI model interactions (Ollama + Gemini)
├── youtube_processor.py    # Video/audio processing
├── requirements.txt        # Python dependencies
├── .env                    # API keys (not committed)
├── .env.example           # API key template
├── .gitignore             # Git exclusions
├── README.md              # Documentation
└── Output/                # Generated study materials
    └── [Video folders]
```

---

## 🔮 Future Enhancements

- [ ] **Web Interface** — Build a Flask/FastAPI front-end for browser-based interaction
- [ ] **Progress Indicators** — Add `tqdm` progress bars for download and transcription steps
- [ ] **Advanced Formatting** — Parse Markdown and apply rich formatting (headings, bold, lists) to `.docx` files
- [ ] **Batch Processing** — Support for processing entire YouTube playlists
- [ ] **Enhanced Error Handling** — Specific exception handling for `pytubefix` and API failures
- [ ] **Multi-language Support** — Extend transcription to non-English videos

---

## 📊 Why This Project Matters

### **Educational Impact**
- **Time Efficiency** — Reduces hours of manual note-taking to minutes
- **Accessibility** — Makes video content more accessible for different learning styles
- **Study Optimization** — Generates flashcards and structured notes automatically

### **Technical Significance**
- **Hybrid AI Architecture** — Demonstrates intelligent model routing for cost optimization
- **Local-First Approach** — Prioritizes privacy and offline capabilities
- **Production-Ready Pipeline** — Shows full-stack integration from API to file system

---

## 🪪 License

This project is licensed under the **MIT License**.  
You are free to clone, modify, and use the code for personal or educational purposes.

---

## 🙏 Acknowledgments

Built with:
- [Ollama](https://ollama.com) for local LLM infrastructure
- [OpenAI Whisper](https://github.com/openai/whisper) for transcription
- [Google Gemini](https://ai.google.dev/) for advanced AI generation
- [pytubefix](https://github.com/JuanBindez/pytubefix) for YouTube integration

---

## 👨‍💻 Author

**Karan Tomar**  
Computer Science Student | AI & Automation Enthusiast  
Berlin, Germany

[GitHub](https://github.com/karantomar11)

---

**⭐ If you find this project useful, please consider giving it a star on GitHub!**
```

