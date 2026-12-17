# Chapter 2 — Build the Multimodal Starter

## 1. Install
Use Python 3.10+, create a virtual environment, and install:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
cp .env.example .env
```

On Windows, use `.venv\\Scripts\\activate` and `copy .env.example .env`.

## 2. Configure a vision model
Set `NANOGPT_API_KEY` and choose a vision-capable model available to your NanoGPT account. The model name is deliberately configurable: availability can differ by account and provider.

## 3. Architecture

```text
Browser form
   | multipart image + question
   v
FastAPI /api/analyze
   | read bounded upload
   v
images.encode_image()
   | data:image/...;base64,...
   v
NanoGPTVisionClient
   | text + image_url message
   v
NanoGPT chat-completions API
   |
   v
JSON answer -> Browser
```

## 4. Read the implementation
- `config.py`: environment configuration.
- `images.py`: allowlist and size checks, then Base64 encoding.
- `client.py`: provider-specific HTTP request.
- `main.py`: web route and HTML response.
- `static/index.html`: upload form and browser-side fetch.

The provider client does not know about FastAPI. The image helper does not know about NanoGPT. This separation makes each piece easier to test and replace.

## 5. Run the app
```bash
uvicorn app.main:app --reload
```
Visit http://127.0.0.1:8000, select a small image, and ask a question.

## 6. Run tests
```bash
pytest
```
The tests cover data URL generation, unsupported media types, empty and oversized uploads, and the basic API routes. They do not call the live model.

## 7. Experiments
Try asking the same question about different images. Then ask a specific question and compare it with a broad description prompt. Record examples where the model misses text, counts objects incorrectly, or assumes details that are not visible.

## Limitations and next steps
This starter stores no history and has no authentication. For production, add authentication, rate limits, structured logging, request timeouts, safer error classification, retention controls, and provider-specific file limits. For learning, a useful next experiment is adding an OCR library and comparing its extracted text with the vision model's answer.
