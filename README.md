#  Prism: Agentic AI Assistant

Prism is an intelligent, agent-based AI assistant capable of processing multiple forms of input—text, PDFs, images, audio, and YouTube URLs—to understand user intents and execute tasks using Google's Gemini model.

##  Features
- **Multi-Modal Input Processing**:
  - **PDFs**: Extracts text via PyMuPDF. Automatically falls back to OCR (`pytesseract`) for scanned documents.
  - **Images**: Extracts text using Tesseract OCR.
  - **Audio**: Transcribes audio files (`.mp3`, `.wav`, `.m4a`) using OpenAI's Whisper model.
  - **YouTube**: Detects YouTube URLs and fetches transcripts automatically using `youtube-transcript-api`.
- **Agentic Planning Architecture**: Prism uses a sophisticated two-step "Plan and Execute" architecture:
  1. **Planning phase**: The agent determines the user's intent (e.g., *summarize, explain code, sentiment analysis, compare, etc.*), creates a step-by-step execution plan, and identifies if the user's request needs clarification.
  2. **Execution phase**: Executes the task based on the extracted context and intent using `gemini-2.5-flash`.
- **Modern Interface**: A beautiful, vanilla HTML/CSS/JS frontend with a responsive dark mode aesthetic, file attachment support, and a collapsible "plan trace" viewer to see the agent's thought process.

##  Tech Stack
- **Frontend**: Vanilla HTML5, CSS3, JavaScript.
- **Backend**: Python, FastAPI.
- **AI/ML Models**: Google Gemini (`gemini-2.5-flash`), OpenAI Whisper (`base` model).
- **Libraries**: PyMuPDF (`fitz`), PyTesseract, Pillow.

##  Getting Started

### Prerequisites
- Python 3.8+
- [Tesseract OCR](https://github.com/tesseract-ocr/tesseract) installed on your system (required for Image and scanned PDF processing).
- FFmpeg installed on your system (required for Whisper audio processing).

### Setup
1. **Setup the backend dependencies:**
   ```bash
   cd backend
   pip install -r requirements.txt
   ```
2. **Environment Variables:**
   Create a `.env` file in the `backend` directory and add your Gemini API key:
   ```env
   GEMINI_API_KEY=your_api_key_here
   ```

### Running the App
1. **Start the FastAPI backend:**
   ```bash
   cd backend
   uvicorn main:app --reload
   ```
   The backend will run on `http://localhost:8000`.
2. **Launch the Frontend:**
   Open `frontend/index.html` in your web browser, or serve it using any simple static file server.
