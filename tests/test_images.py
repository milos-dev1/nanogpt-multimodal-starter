import pytest

from app.images import encode_image


PNG_HEADER = b"\x89PNG\r\n\x1a\n"
JPEG_HEADER = b"\xff\xd8\xff"
WEBP_HEADER = b"RIFF\x04\x00\x00\x00WEBP"


def test_encode_png_as_data_url():
    assert encode_image(PNG_HEADER + b"data", "image/png", 20).startswith(
        "data:image/png;base64,"
    )


def test_accept_supported_image_signatures():
    assert encode_image(JPEG_HEADER + b"data", "image/jpeg", 20).startswith(
        "data:image/jpeg;base64,"
    )
    assert encode_image(WEBP_HEADER + b"data", "image/webp", 20).startswith(
        "data:image/webp;base64,"
    )


def test_reject_unsupported_type():
    with pytest.raises(ValueError, match="PNG, JPEG, or WebP"):
        encode_image(b"abc", "text/plain", 10)


def test_reject_empty_image():
    with pytest.raises(ValueError, match="empty"):
        encode_image(b"", "image/png", 10)


def test_reject_oversized_image():
    with pytest.raises(ValueError, match="too large"):
        encode_image(PNG_HEADER, "image/png", 4)


def test_reject_mismatched_file_signature():
    with pytest.raises(ValueError, match="do not match"):
        encode_image(b"not really a PNG", "image/png", 100)
