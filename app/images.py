"""Validate image uploads and encode them for a vision API."""

import base64


# The browser's MIME type is user-controlled. Check the file signature too so
# a text file cannot be relabelled as an image and forwarded to the provider.
IMAGE_SIGNATURES = {
    "image/png": lambda data: data.startswith(b"\x89PNG\r\n\x1a\n"),
    "image/jpeg": lambda data: data.startswith(b"\xff\xd8\xff"),
    "image/webp": lambda data: (
        len(data) >= 12 and data.startswith(b"RIFF") and data[8:12] == b"WEBP"
    ),
}


def encode_image(data: bytes, content_type: str, max_bytes: int) -> str:
    """Validate basic format/size properties and return a Base64 data URL.

    Signature checks are a useful first filter, not a complete image decoder.
    A production upload service should also decode images, cap pixel dimensions,
    and reject malformed or decompression-bomb files.
    """
    if content_type not in IMAGE_SIGNATURES:
        raise ValueError("Please upload a PNG, JPEG, or WebP image.")
    if not data:
        raise ValueError("The uploaded image is empty.")
    if len(data) > max_bytes:
        raise ValueError(f"Image is too large. Maximum size is {max_bytes} bytes.")
    if not IMAGE_SIGNATURES[content_type](data):
        raise ValueError("The file contents do not match the selected image type.")

    encoded = base64.b64encode(data).decode("ascii")
    return f"data:{content_type};base64,{encoded}"
