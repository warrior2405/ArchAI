"""
Ollama client.

IMPORTANT — sandbox limitation, not a design gap: this build environment
has no network access to Ollama's install/registry domains or to a
local Ollama server, so this class cannot be exercised against a real
model here. It's written to match Ollama's actual documented HTTP API
(`POST /api/generate`) and the exact config values from Ch5C 5C.6, but
"correct against the docs" and "verified against real model output"
are different claims — only the second one is a finished Phase 4 per
the build plan (Section 11's Phase 4 split-of-work note).

What IS tested here: everything in extraction.py that calls this
class through the `OllamaClientProtocol` interface below, using a
stub that returns real Ollama-shaped responses. That proves the
pipeline's parsing/conversion/confidence logic is correct; it does not
prove the model's actual answers are.
"""
import json
import time
from typing import Protocol

import requests

from app.config import settings

OLLAMA_TEMPERATURE = 0.05
OLLAMA_MAX_TOKENS = 300
OLLAMA_TOP_P = 0.9
OLLAMA_TIMEOUT_SECONDS = 10
OLLAMA_MAX_RETRIES = 2


class OllamaClientProtocol(Protocol):
    """extraction.py depends on this shape, not on OllamaClient
    directly — lets tests substitute a stub with zero network calls."""
    def generate(self, system_prompt: str, user_prompt: str) -> str: ...


class OllamaUnavailableError(Exception):
    """Raised after retries are exhausted. Callers (extraction.py)
    catch this and fall back to the regex-based extractor."""


class OllamaClient:
    def __init__(self, host: str | None = None, model: str | None = None):
        self.host = host or settings.OLLAMA_HOST
        self.model = model or settings.OLLAMA_MODEL

    def generate(self, system_prompt: str, user_prompt: str) -> str:
        """Returns the raw text response. Raises OllamaUnavailableError
        after OLLAMA_MAX_RETRIES failed attempts (timeout or connection
        error) — per Ch5C 5C.6: 'Network or model errors should not
        stall the conversation.'"""
        last_error: Exception | None = None
        for attempt in range(OLLAMA_MAX_RETRIES + 1):
            try:
                response = requests.post(
                    f"{self.host}/api/generate",
                    json={
                        "model": self.model,
                        "system": system_prompt,
                        "prompt": user_prompt,
                        "stream": False,
                        "options": {
                            "temperature": OLLAMA_TEMPERATURE,
                            "top_p": OLLAMA_TOP_P,
                            "num_predict": OLLAMA_MAX_TOKENS,
                        },
                    },
                    timeout=OLLAMA_TIMEOUT_SECONDS,
                )
                response.raise_for_status()
                return response.json()["response"]
            except (requests.RequestException, KeyError, json.JSONDecodeError) as e:
                last_error = e
                if attempt < OLLAMA_MAX_RETRIES:
                    time.sleep(0.5)
        raise OllamaUnavailableError(
            f"Ollama unreachable after {OLLAMA_MAX_RETRIES + 1} attempts: {last_error}"
        )
