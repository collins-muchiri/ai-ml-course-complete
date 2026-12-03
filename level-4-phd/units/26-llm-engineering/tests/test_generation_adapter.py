"""Offline tests for the optional Unit 26 generation adapter."""

from __future__ import annotations

import json
import unittest
from typing import Self
from unittest.mock import patch
from urllib.error import URLError
from urllib.request import Request

from generation_adapter import FakeTextGenerator, OllamaGenerator


class MockResponse:
    def __init__(self, payload: dict[str, str]) -> None:
        self.raw = json.dumps(payload).encode("utf-8")

    def __enter__(self) -> Self:
        return self

    def __exit__(self, *_args: object) -> None:
        return None

    def read(self) -> bytes:
        return self.raw


class GenerationAdapterTests(unittest.TestCase):
    def test_fake_generator_is_deterministic(self) -> None:
        generator = FakeTextGenerator("Answer with evidence.")
        self.assertEqual(generator.generate("Question"), "Answer with evidence.")

    def test_fake_generator_rejects_empty_prompt(self) -> None:
        with self.assertRaises(ValueError):
            FakeTextGenerator().generate("  ")

    def test_ollama_sends_non_streaming_request(self) -> None:
        generator = OllamaGenerator(model="test-model", host="http://localhost:11434")
        with patch(
            "generation_adapter.urlopen",
            return_value=MockResponse({"response": "  supported answer  "}),
        ) as mocked:
            result = generator.generate("What does the source say?")

        self.assertEqual(result, "supported answer")
        request = mocked.call_args.args[0]
        self.assertIsInstance(request, Request)
        self.assertEqual(request.full_url, "http://localhost:11434/api/generate")
        body = json.loads(request.data.decode("utf-8"))
        self.assertEqual(body["model"], "test-model")
        self.assertEqual(body["stream"], False)

    def test_ollama_reports_unavailable_service(self) -> None:
        generator = OllamaGenerator()
        with (
            patch("generation_adapter.urlopen", side_effect=URLError("offline")),
            self.assertRaisesRegex(RuntimeError, "Could not reach Ollama"),
        ):
            generator.generate("Question")

    def test_ollama_rejects_empty_response(self) -> None:
        generator = OllamaGenerator()
        with (
            patch(
                "generation_adapter.urlopen",
                return_value=MockResponse({"response": "  "}),
            ),
            self.assertRaisesRegex(RuntimeError, "did not contain generated text"),
        ):
            generator.generate("Question")

    def test_ollama_requires_http_host_and_positive_timeout(self) -> None:
        with self.assertRaises(ValueError):
            OllamaGenerator(host="localhost:11434")
        with self.assertRaises(ValueError):
            OllamaGenerator(timeout=0)


if __name__ == "__main__":
    unittest.main()
