from __future__ import annotations

import json
from collections.abc import Callable

import requests

from jarvis.config import DEFAULT_MODEL, OLLAMA_BASE_URL


class OllamaClient:
    def __init__(self, base_url: str = OLLAMA_BASE_URL):
        self.base_url = base_url.rstrip("/")

    def list_models(self) -> list[str]:
        try:
            res = requests.get(f"{self.base_url}/api/tags", timeout=2)
            res.raise_for_status()
            payload = res.json()
            return [m["name"] for m in payload.get("models", [])]
        except Exception:
            return []

    def chat_stream(
        self,
        messages: list[dict[str, str]],
        model: str = DEFAULT_MODEL,
        on_token: Callable[[str], None] | None = None,
    ) -> str:
        payload = {"model": model, "messages": messages, "stream": True}
        text_parts: list[str] = []
        try:
            with requests.post(
                f"{self.base_url}/api/chat", json=payload, stream=True, timeout=60
            ) as res:
                res.raise_for_status()
                for line in res.iter_lines(decode_unicode=True):
                    if not line:
                        continue
                    chunk = json.loads(line)
                    message = chunk.get("message", {})
                    token = message.get("content", "")
                    if token:
                        text_parts.append(token)
                        if on_token:
                            on_token(token)
        except Exception as exc:
            return f"Ollama unavailable: {exc}"
        return "".join(text_parts)
