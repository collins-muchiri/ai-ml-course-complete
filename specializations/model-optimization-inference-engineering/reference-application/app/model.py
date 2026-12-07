"""Validated JSON model loading and NumPy inference for FP32 and INT8 variants."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import numpy as np


class ModelBundle:
    """Small inference engine with explicit model and feature validation."""

    def __init__(self, artifact: dict[str, Any]) -> None:
        self.artifact = artifact
        self.model_name = str(artifact["model_name"])
        self.model_version = str(artifact["model_version"])
        self.feature_count = int(artifact["feature_count"])
        baseline = artifact["baseline"]
        self.mean = np.asarray(baseline["mean"], dtype=np.float32)
        self.scale = np.asarray(baseline["scale"], dtype=np.float32)
        self.weights = np.asarray(baseline["weights"], dtype=np.float32)
        self.bias = float(baseline["bias"])

        if self.feature_count <= 0:
            raise ValueError("feature_count must be positive")
        for name, vector in (
            ("mean", self.mean),
            ("scale", self.scale),
            ("weights", self.weights),
        ):
            if vector.shape != (self.feature_count,):
                raise ValueError(f"Invalid {name} shape in model artifact")
            if not np.isfinite(vector).all():
                raise ValueError(f"Non-finite values in model artifact: {name}")
        if np.any(self.scale <= 0):
            raise ValueError("All standardisation scale values must be positive")
        if not np.isfinite(self.bias):
            raise ValueError("Model bias must be finite")

        quantized = artifact.get("quantized")
        self.quantized_weights: np.ndarray | None = None
        self.quantized_scale: float | None = None
        if quantized is not None:
            self.quantized_weights = np.asarray(quantized["weights_int8"], dtype=np.int8)
            self.quantized_scale = float(quantized["weight_scale"])
            if self.quantized_weights.shape != (self.feature_count,):
                raise ValueError("Invalid quantized weight shape in model artifact")
            if not np.isfinite(self.quantized_scale) or self.quantized_scale <= 0:
                raise ValueError("Quantized weight scale must be finite and positive")

    @classmethod
    def load(cls, path: str | Path) -> "ModelBundle":
        """Load a JSON artifact. JSON avoids unsafe pickle deserialisation."""
        source = Path(path)
        with source.open("r", encoding="utf-8") as handle:
            artifact = json.load(handle)
        if not isinstance(artifact, dict):
            raise ValueError("Model artifact root must be a JSON object")
        return cls(artifact)

    @property
    def variants(self) -> list[str]:
        variants = ["fp32"]
        if self.quantized_weights is not None:
            variants.append("int8")
        return variants

    def metadata(self) -> dict[str, Any]:
        return {
            "model_name": self.model_name,
            "model_version": self.model_version,
            "task": self.artifact.get("task", "unknown"),
            "feature_count": self.feature_count,
            "feature_names": self.artifact.get("feature_names", []),
            "variants": self.variants,
            "quantization": (
                self.artifact["quantized"].get("method")
                if self.artifact.get("quantized")
                else None
            ),
        }

    def predict_proba(
        self,
        features: list[float] | np.ndarray,
        variant: str = "fp32",
    ) -> np.ndarray:
        """Return two-column class probabilities for one or more feature rows."""
        matrix = np.asarray(features, dtype=np.float32)
        if matrix.ndim == 1:
            matrix = matrix.reshape(1, -1)
        if matrix.ndim != 2 or matrix.shape[1] != self.feature_count:
            raise ValueError(
                f"Expected a two-dimensional input with {self.feature_count} features"
            )
        if matrix.shape[0] == 0:
            raise ValueError("At least one feature row is required")
        if not np.isfinite(matrix).all():
            raise ValueError("Input features must all be finite numbers")

        if variant == "fp32":
            weights = self.weights
        elif variant == "int8":
            if self.quantized_weights is None or self.quantized_scale is None:
                raise ValueError("INT8 variant is unavailable; run the quantisation experiment")
            weights = self.quantized_weights.astype(np.float32) * self.quantized_scale
        else:
            raise ValueError("Model variant must be 'fp32' or 'int8'")

        standardised = (matrix - self.mean) / self.scale
        logits = np.clip(standardised @ weights + self.bias, -60.0, 60.0)
        positive_probability = 1.0 / (1.0 + np.exp(-logits))
        return np.column_stack((1.0 - positive_probability, positive_probability))

    def predict(self, features: list[float] | np.ndarray, variant: str = "fp32") -> np.ndarray:
        """Return class labels for one or more feature rows."""
        probabilities = self.predict_proba(features, variant=variant)
        return (probabilities[:, 1] >= 0.5).astype(np.int64)
