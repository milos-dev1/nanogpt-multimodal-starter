"""NanoGPT-compatible multimodal chat client."""
import httpx

class NanoGPTVisionClient:
    def __init__(self, api_key: str, base_url: str, model: str, timeout: float = 90.0):
        if not api_key:
            raise ValueError("NANOGPT_API_KEY is missing. Configure your .env file.")
        self.api_key, self.base_url, self.model = api_key, base_url.rstrip("/"), model
        self.timeout = timeout

    def analyze(self, image_url: str, question: str) -> str:
        response = httpx.post(
            f"{self.base_url}/chat/completions",
            headers={"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"},
            json={"model": self.model, "messages": [{"role": "user", "content": [
                {"type": "text", "text": question},
                {"type": "image_url", "image_url": {"url": image_url}},
            ]}], "temperature": 0.2},
            timeout=self.timeout,
        )
        response.raise_for_status()
        try:
            return str(response.json()["choices"][0]["message"]["content"]).strip()
        except (KeyError, IndexError, TypeError) as exc:
            raise ValueError("NanoGPT returned an unexpected response.") from exc
