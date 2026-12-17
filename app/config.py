"""Centralized application settings."""
import os
from dataclasses import dataclass
from dotenv import load_dotenv
load_dotenv()

@dataclass(frozen=True)
class Settings:
    api_key: str = os.getenv("NANOGPT_API_KEY", "")
    base_url: str = os.getenv("NANOGPT_BASE_URL", "https://nano-gpt.com/api/v1").rstrip("/")
    model: str = os.getenv("NANOGPT_MODEL", "gpt-4o")
    max_image_bytes: int = int(os.getenv("MAX_IMAGE_BYTES", "5242880"))
settings = Settings()
