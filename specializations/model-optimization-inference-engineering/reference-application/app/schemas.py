"""HTTP request and response contracts."""

from typing import Literal

from pydantic import BaseModel, Field, FiniteFloat

ModelVariant = Literal["fp32", "int8"]


class PredictionRequest(BaseModel):
    model: ModelVariant = "fp32"
    features: list[FiniteFloat] = Field(min_length=12, max_length=12)


class BatchPredictionRequest(BaseModel):
    model: ModelVariant = "fp32"
    inputs: list[list[FiniteFloat]] = Field(min_length=1, max_length=128)


class PredictionResult(BaseModel):
    prediction: int
    probability_positive: float
    model_variant: ModelVariant
    model_version: str


class PredictionResponse(PredictionResult):
    latency_ms: float


class BatchPredictionResponse(BaseModel):
    count: int
    model_variant: ModelVariant
    model_version: str
    latency_ms: float
    predictions: list[PredictionResult]


class ModelMetadataResponse(BaseModel):
    model_name: str
    model_version: str
    task: str
    feature_count: int
    feature_names: list[str]
    variants: list[str]
    quantization: str | None


class HealthResponse(BaseModel):
    status: str
    service: str
