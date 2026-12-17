# NanoGPT Multimodal Starter

A small educational image-understanding app. Upload a picture, ask a question about it, and send both text and image content to a NanoGPT-compatible vision model.

## What you will learn

- How multimodal messages differ from text-only prompts.
- How an image is encoded as a Base64 data URL.
- Why the server validates upload size, MIME type, and file signature.
- How to separate image handling from provider communication.
- How to test image handling without a live API key.

## Run locally

    git clone https://github.com/milos-dev1/nanogpt-multimodal-starter.git
    cd nanogpt-multimodal-starter
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -e ".[dev]"
    cp .env.example .env

Set NANOGPT_API_KEY and a vision-capable NANOGPT_MODEL in .env, then run:

    uvicorn app.main:app --reload

Open http://127.0.0.1:8000.

## Tests and learning chapters

    pytest -q

- [Chapter 1 — Multimodal AI Basics](docs/01-concepts.md)
- [Chapter 2 — Build the Multimodal Starter](docs/02-build-guide.md)

## Safety and limitations

The app accepts PNG, JPEG, and WebP files up to the configured size limit. The image is sent to the configured provider; do not upload private or sensitive images. Signature checks are an initial filter, not full image decoding. The teaching version keeps no image history and has no authentication. It does not implement OCR pipelines, object detection, or image editing.
