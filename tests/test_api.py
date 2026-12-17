from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    assert client.get("/health").json() == {"status": "ok"}

def test_home_page():
    response = client.get("/")
    assert response.status_code == 200
    assert "Image Q&amp;A" in response.text

def test_upload_rejects_text_file():
    response = client.post("/api/analyze", data={"question":"What is this?"}, files={"image":("note.txt", b"hello", "text/plain")})
    assert response.status_code == 400
