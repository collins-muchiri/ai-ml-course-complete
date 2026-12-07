"""Shared deterministic model fixture for unit and API tests."""

from __future__ import annotations

from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app.main import create_app
from app.quantization import quantize_model
from app.training import train_model


@pytest.fixture
def model_path(tmp_path: Path) -> Path:
    destination = tmp_path / "model.json"
    train_model(destination)
    quantize_model(destination)
    return destination


@pytest.fixture
def client(model_path: Path):
    with TestClient(create_app(model_path)) as test_client:
        yield test_client
