"""FastAPI application factory and inference routes."""

from __future__ import annotations

import logging
import os
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from pathlib import Path
from time import perf_counter_ns
from typing import Any

import numpy as np
from fastapi import FastAPI, HTTPException, Request, status

from app.metrics import ServiceMetrics
from app.model import ModelBundle
from app.schemas import (
    BatchPredictionRequest,
    BatchPredictionResponse,
    HealthResponse,
    ModelMetadataResponse,
    PredictionRequest,
    PredictionResponse,
    PredictionResult,
)

LOGGER = logging.getLogger("inference-serving")
DEFAULT_MODEL_PATH = Path(__file__).parent / "artifacts" / "model.json"


def create_app(model_path: str | Path | None = None) -> FastAPI:
    """Create an application instance with an independently configurable model path."""
    resolved_model_path = Path(model_path or os.getenv("MODEL_PATH", str(DEFAULT_MODEL_PATH)))
    metrics = ServiceMetrics()

    @asynccontextmanager
    async def lifespan(application: FastAPI) -> AsyncIterator[None]:
        application.state.model_bundle = None
        try:
            application.state.model_bundle = ModelBundle.load(resolved_model_path)
            LOGGER.info("Loaded model from %s", resolved_model_path)
        except (FileNotFoundError, ValueError, KeyError, TypeError):
            LOGGER.exception("Model unavailable at startup: %s", resolved_model_path)
        yield

    application = FastAPI(
        title="Inference Serving Reference API",
        description=(
            "CPU-first reference service for model inference, benchmarking and "
            "an educational INT8 quantisation experiment."
        ),
        version="0.1.0",
        lifespan=lifespan,
    )
    application.state.metrics = metrics

    @application.middleware("http")
    async def collect_request_metrics(request: Request, call_next: Any) -> Any:
        started = perf_counter_ns()
        failed = False
        try:
            response = await call_next(request)
            failed = response.status_code >= 400
            return response
        except Exception:
            failed = True
            raise
        finally:
            if request.url.path.startswith("/v1/"):
                metrics.record((perf_counter_ns() - started) / 1_000_000, failed)

    def require_model(request: Request) -> ModelBundle:
        bundle = request.app.state.model_bundle
        if bundle is None:
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail="Model is not ready. Generate the model artifact and restart the service.",
            )
        return bundle

    @application.get("/health/live", response_model=HealthResponse, tags=["health"])
    def liveness() -> HealthResponse:
        return HealthResponse(status="alive", service="inference-serving")

    @application.get("/health/ready", response_model=HealthResponse, tags=["health"])
    def readiness(request: Request) -> HealthResponse:
        if request.app.state.model_bundle is None:
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail="Model is not loaded",
            )
        return HealthResponse(status="ready", service="inference-serving")

    @application.get("/v1/model", response_model=ModelMetadataResponse, tags=["model"])
    def model_metadata(request: Request) -> dict[str, Any]:
        return require_model(request).metadata()

    @application.post("/v1/predict", response_model=PredictionResponse, tags=["inference"])
    def predict(payload: PredictionRequest, request: Request) -> PredictionResponse:
        bundle = require_model(request)
        started = perf_counter_ns()
        try:
            probabilities = bundle.predict_proba(
                np.asarray(payload.features, dtype=np.float32),
                variant=payload.model,
            )
        except ValueError as exc:
            raise HTTPException(status_code=422, detail=str(exc)) from exc
        probability = float(probabilities[0, 1])
        return PredictionResponse(
            prediction=int(probability >= 0.5),
            probability_positive=probability,
            model_variant=payload.model,
            model_version=bundle.model_version,
            latency_ms=round((perf_counter_ns() - started) / 1_000_000, 4),
        )

    @application.post(
        "/v1/predict/batch",
        response_model=BatchPredictionResponse,
        tags=["inference"],
    )
    def predict_batch(
        payload: BatchPredictionRequest,
        request: Request,
    ) -> BatchPredictionResponse:
        bundle = require_model(request)
        started = perf_counter_ns()
        try:
            probabilities = bundle.predict_proba(
                np.asarray(payload.inputs, dtype=np.float32),
                variant=payload.model,
            )[:, 1]
        except ValueError as exc:
            raise HTTPException(status_code=422, detail=str(exc)) from exc
        elapsed = round((perf_counter_ns() - started) / 1_000_000, 4)
        predictions = [
            PredictionResult(
                prediction=int(probability >= 0.5),
                probability_positive=float(probability),
                model_variant=payload.model,
                model_version=bundle.model_version,
            )
            for probability in probabilities
        ]
        return BatchPredictionResponse(
            count=len(predictions),
            model_variant=payload.model,
            model_version=bundle.model_version,
            latency_ms=elapsed,
            predictions=predictions,
        )

    @application.get("/metrics", tags=["operations"])
    def service_metrics(request: Request) -> dict[str, Any]:
        return request.app.state.metrics.snapshot()

    return application


app = create_app()
