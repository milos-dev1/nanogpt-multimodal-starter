"""FastAPI application and tiny browser interface."""
from pathlib import Path
from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.responses import HTMLResponse
from app.client import NanoGPTVisionClient
from app.config import settings
from app.images import encode_image

app = FastAPI(title="NanoGPT Multimodal Starter", version="0.1.0")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/", response_class=HTMLResponse)
def home():
    return HTMLResponse((Path(__file__).parent / "static" / "index.html").read_text(encoding="utf-8"))

@app.post("/api/analyze")
async def analyze(question: str = Form("Describe this image."), image: UploadFile = File(...)):
    try:
        content = await image.read(settings.max_image_bytes + 1)
        data_url = encode_image(content, image.content_type or "", settings.max_image_bytes)
        client = NanoGPTVisionClient(settings.api_key, settings.base_url, settings.model)
        answer = client.analyze(data_url, question.strip() or "Describe this image.")
        return {"answer": answer, "model": settings.model}
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except Exception as exc:
        # Provider/network errors are returned as a generic message, not raw credentials or traces.
        raise HTTPException(status_code=502, detail="The image analysis request failed. Check provider settings and try again.") from exc
