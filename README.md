# NanoGPT Multimodal Starter

A small educational image-understanding app. Upload a picture, ask a question about it, and send both text and image content to a NanoGPT-compatible vision model.

## What you will learn
- How multimodal messages differ from text-only prompts.
- How an image is encoded as a data URL.
- How FastAPI receives an uploaded image safely.
- How to keep provider calls separate from web routes.
- How to test image handling without a real API key.

## Run locally
```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
cp .env.example .env
# Set NANOGPT_API_KEY and a vision-capable NANOGPT_MODEL in .env
uvicorn app.main:app --reload
```
Open http://127.0.0.1:8000.

## Configuration
NanoGPT model availability changes. Set `NANOGPT_MODEL` to a vision-capable model enabled for your account. The app uses the OpenAI-compatible chat-completions format with an image data URL.

## Safety and limitations
- Accepts PNG, JPEG, and WebP files up to 5 MB.
- The image is sent to the configured provider; do not upload private or sensitive images.
- This teaching version keeps no image history and has no user authentication.
- It does not perform OCR pipelines, object detection, or image editing.
