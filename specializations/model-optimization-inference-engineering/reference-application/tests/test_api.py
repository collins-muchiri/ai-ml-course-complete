"""FastAPI contract, readiness and prediction tests."""

from __future__ import annotations

import numpy as np


def test_health_endpoints(client):
    assert client.get("/health/live").status_code == 200
    response = client.get("/health/ready")
    assert response.status_code == 200
    assert response.json()["status"] == "ready"


def test_model_metadata(client):
    response = client.get("/v1/model")
    assert response.status_code == 200
    assert response.json()["feature_count"] == 12
    assert response.json()["variants"] == ["fp32", "int8"]


def test_single_prediction_fp32_and_int8(client):
    payload = {"features": [0.1] * 12}
    fp32 = client.post("/v1/predict", json=payload)
    int8 = client.post("/v1/predict", json={**payload, "model": "int8"})
    assert fp32.status_code == 200
    assert int8.status_code == 200
    assert fp32.json()["model_variant"] == "fp32"
    assert int8.json()["model_variant"] == "int8"
    assert 0.0 <= fp32.json()["probability_positive"] <= 1.0
    assert fp32.json()["latency_ms"] >= 0.0


def test_batch_prediction(client):
    payload = {"model": "fp32", "inputs": np.zeros((4, 12)).tolist()}
    response = client.post("/v1/predict/batch", json=payload)
    assert response.status_code == 200
    assert response.json()["count"] == 4
    assert len(response.json()["predictions"]) == 4


def test_input_validation_returns_422(client):
    response = client.post("/v1/predict", json={"features": [1.0, 2.0]})
    assert response.status_code == 422


def test_metrics_track_inference_requests(client):
    client.post("/v1/predict", json={"features": [0.0] * 12})
    response = client.get("/metrics")
    assert response.status_code == 200
    assert response.json()["requests_total"] >= 1
    assert response.json()["latency_window_size"] >= 1


def test_liveness_does_not_require_model_artifact(tmp_path):
    from fastapi.testclient import TestClient

    from app.main import create_app

    with TestClient(create_app(tmp_path / "missing.json")) as test_client:
        assert test_client.get("/health/live").status_code == 200
        assert test_client.get("/health/ready").status_code == 503
        response = test_client.post(
            "/v1/predict",
            json={"features": [0.0] * 12},
        )
        assert response.status_code == 503


def test_invalid_model_artifact_keeps_service_unready(tmp_path):
    from fastapi.testclient import TestClient

    from app.main import create_app

    model_path = tmp_path / "invalid.json"
    model_path.write_text("[]", encoding="utf-8")

    with TestClient(create_app(model_path)) as test_client:
        assert test_client.get("/health/live").status_code == 200
        assert test_client.get("/health/ready").status_code == 503

