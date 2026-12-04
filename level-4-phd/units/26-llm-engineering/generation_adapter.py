"""Optional local Ollama text-generation adapter for Unit 26.

The core RAG notebook remains offline. This module is an optional extension;
it uses Python's standard library and never requires credentials.
"""

from __future__ import annotations

import json
import os
from typing import Protocol
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


class TextGenerator(Protocol):
    """Minimal provider-neutral text generation interface."""

    def generate(self, prompt: str) -> str:
        """Generate one response for a prompt."""
        ...


class FakeTextGenerator:
    """Deterministic generator for tests and offline demonstrations."""

    def __init__(self, response: str = "Evidence is insufficient to answer.") -> None:
        self.response = response

    def generate(self, prompt: str) -> str:
        if not prompt.strip():
            raise ValueError("Prompt must not be empty.")
        return self.response


class OllamaGenerator:
    """Call a local Ollama server through its non-streaming generate API.

    Configure with OLLAMA_HOST (default http://localhost:11434) and
    OLLAMA_MODEL (default llama3.2:3b). The model must already be available
    to the local Ollama installation.
    """

    def __init__(
        self,
        model: str | None = None,
        host: str | None = None,
        timeout: float = 90.0,
    ) -> None:
        self.model = model or os.getenv("OLLAMA_MODEL", "llama3.2:3b")
        self.host = (host or os.getenv("OLLAMA_HOST", "http://localhost:11434")).rstrip("/")
        self.timeout = timeout
        if not self.model.strip():
            raise ValueError("Model name must not be empty.")
        if not self.host.startswith(("http://", "https://")):
            raise ValueError("OLLAMA_HOST must use http:// or https://.")
        if timeout <= 0:
            raise ValueError("Timeout must be greater than zero.")

    def generate(self, prompt: str) -> str:
        if not prompt.strip():
            raise ValueError("Prompt must not be empty.")

        payload = json.dumps({"model": self.model, "prompt": prompt, "stream": False}).encode(
            "utf-8"
        )
        request = Request(
            f"{self.host}/api/generate",
            data=payload,
            headers={"Content-Type": "application/json"},
            method="POST",
        )

        try:
            with urlopen(request, timeout=self.timeout) as response:
                raw = response.read().decode("utf-8")
        except HTTPError as exc:
            raise RuntimeError(f"Ollama returned HTTP {exc.code}.") from exc
        except URLError as exc:
            raise RuntimeError(
                "Could not reach Ollama. Confirm that the local service is running."
            ) from exc
        except TimeoutError as exc:
            raise RuntimeError("Ollama request timed out.") from exc

        try:
            result = json.loads(raw)
        except json.JSONDecodeError as exc:
            raise RuntimeError("Ollama returned invalid JSON.") from exc

        generated = result.get("response")
        if not isinstance(generated, str) or not generated.strip():
            raise RuntimeError("Ollama response did not contain generated text.")
        return generated.strip()
