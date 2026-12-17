import pytest
from app.images import encode_image

def test_encode_png_as_data_url():
    assert encode_image(b"abc", "image/png", 10).startswith("data:image/png;base64,")

def test_reject_unsupported_type():
    with pytest.raises(ValueError):
        encode_image(b"abc", "text/plain", 10)

def test_reject_empty_image():
    with pytest.raises(ValueError):
        encode_image(b"", "image/png", 10)

def test_reject_oversized_image():
    with pytest.raises(ValueError):
        encode_image(b"12345", "image/png", 4)
