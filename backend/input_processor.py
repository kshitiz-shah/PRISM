import fitz  # PyMuPDF
import pytesseract
from PIL import Image
import whisper
import io
import re

# for pdf 
def extract_pdf(file_bytes: bytes) -> str:
    doc = fitz.open(stream=file_bytes, filetype="pdf")
    text = ""
    for page in doc:
        text += page.get_text()
    
    # fallback to OCR if no text found (scanned PDF)
    if not text.strip():
        for page in doc:
            pix = page.get_pixmap()
            img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
            text += pytesseract.image_to_string(img)
    
    return text.strip()


#image 
def extract_image(file_bytes: bytes) -> str:
    img = Image.open(io.BytesIO(file_bytes))
    text = pytesseract.image_to_string(img)
    return text.strip()

#audio

def extract_audio(file_bytes: bytes, filename: str) -> str:
    # save temp file since whisper needs a path
    import tempfile, os
    suffix = os.path.splitext(filename)[-1]
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        tmp.write(file_bytes)
        tmp_path = tmp.name
    
    model = whisper.load_model("base")
    result = model.transcribe(tmp_path)
    os.remove(tmp_path)
    return result["text"].strip()


#youtube url detector
def extract_youtube_urls(text: str) -> list:
    pattern = r'(https?://(?:www\.)?(?:youtube\.com/watch\?v=|youtu\.be/)[\w\-]+)'
    return re.findall(pattern, text)



# ── MAIN PROCESSOR ────────────────────────────────────
async def process_inputs(files: list, query: str) -> dict:
    extracted = []

    for file in files:
        file_bytes = await file.read()
        name = file.filename.lower()

        if name.endswith(".pdf"):
            text = extract_pdf(file_bytes)
            extracted.append({"type": "pdf", "name": file.filename, "text": text})

        elif name.endswith((".jpg", ".jpeg", ".png")):
            text = extract_image(file_bytes)
            extracted.append({"type": "image", "name": file.filename, "text": text})

        elif name.endswith((".mp3", ".wav", ".m4a")):
            text = extract_audio(file_bytes, file.filename)
            extracted.append({"type": "audio", "name": file.filename, "text": text})

    # combine everything into one context string
    combined = ""
    for item in extracted:
        combined += f"\n[{item['type'].upper()} — {item['name']}]\n{item['text']}\n"
    
    if query:
        combined += f"\n[USER QUERY]\n{query}\n"

    youtube_urls = extract_youtube_urls(combined)

    return {
        "extracted": extracted,
        "combined_context": combined.strip(),
        "youtube_urls": youtube_urls
    }