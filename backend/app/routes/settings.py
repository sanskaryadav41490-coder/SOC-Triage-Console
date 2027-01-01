
from pathlib import Path
from typing import Literal

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

router = APIRouter(prefix="/api/settings", tags=["AI Settings"])

# Project root मधील .env file
ENV_FILE = Path(__file__).resolve().parents[3] / ".env"


class AISettings(BaseModel):
    provider: Literal["openrouter", "nvidia"]
    api_key: str = Field(min_length=1)


@router.get("/ai")
def get_ai_settings():
    provider = "openrouter"
    configured = False

    if ENV_FILE.exists():
        for line in ENV_FILE.read_text(encoding="utf-8").splitlines():
            if line.startswith("AI_PROVIDER="):
                provider = line.split("=", 1)[1].strip()
            elif line.startswith("AI_API_KEY="):
                configured = bool(line.split("=", 1)[1].strip())

    return {
        "provider": provider,
        "configured": configured
    }


@router.post("/ai")
def save_ai_settings(settings: AISettings):
    api_key = settings.api_key.strip()

    if not api_key or "\n" in api_key or "\r" in api_key:
        raise HTTPException(
            status_code=400,
            detail="Invalid API key"
        )

    existing_lines = []

    if ENV_FILE.exists():
        existing_lines = ENV_FILE.read_text(
            encoding="utf-8"
        ).splitlines()

    existing_lines = [
        line for line in existing_lines
        if not line.startswith("AI_PROVIDER=")
        and not line.startswith("AI_API_KEY=")
    ]

    existing_lines.append(f"AI_PROVIDER={settings.provider}")
    existing_lines.append(f"AI_API_KEY={api_key}")

    ENV_FILE.write_text(
        "\n".join(existing_lines) + "\n",
        encoding="utf-8"
    )

    return {
        "message": "AI settings saved successfully",
        "provider": settings.provider,
        "configured": True
    }
