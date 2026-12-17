"""Validate image uploads and encode them for a vision API."""
import base64

ALLOWED_TYPES = {"image/png", "image/jpeg", "image/webp"}

def encode_image(data: bytes, content_type: str, max_bytes: int) -> str:
    if content_type not in ALLOWED_TYPES:
        raise ValueError("Please upload a PNG, JPEG, or WebP image.")
    if not data:
        raise ValueError("The uploaded image is empty.")
    if len(data) > max_bytes:
        raise ValueError(f"Image is too large. Maximum size is {max_bytes} bytes.")
    encoded = base64.b64encode(data).decode("ascii")
    return f"data:{content_type};base64,{encoded}"
