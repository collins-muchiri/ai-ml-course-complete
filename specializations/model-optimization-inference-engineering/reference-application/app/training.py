"""Deterministic training utilities for the CPU-first demonstration model."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import numpy as np
from sklearn.datasets import make_classification
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

FEATURE_COUNT = 12
RANDOM_STATE = 42


def make_dataset() -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Return a deterministic synthetic binary-classification train/test split."""
    features, labels = make_classification(
        n_samples=2400,
        n_features=FEATURE_COUNT,
        n_informative=8,
        n_redundant=2,
        n_repeated=0,
        n_classes=2,
        class_sep=1.25,
        flip_y=0.015,
        random_state=RANDOM_STATE,
    )
    return train_test_split(
        features.astype(np.float32),
        labels.astype(np.int64),
        test_size=0.25,
        random_state=RANDOM_STATE,
        stratify=labels,
    )


def sigmoid(logits: np.ndarray) -> np.ndarray:
    """Numerically stable sigmoid for bounded demonstration logits."""
    return 1.0 / (1.0 + np.exp(-np.clip(logits, -60.0, 60.0)))


def predict_from_parameters(
    features: np.ndarray,
    mean: np.ndarray,
    scale: np.ndarray,
    weights: np.ndarray,
    bias: float,
) -> np.ndarray:
    """Predict positive-class probabilities from exported linear-model parameters."""
    transformed = (features - mean) / scale
    return sigmoid(transformed @ weights + bias)


def train_model(output_path: str | Path) -> dict[str, Any]:
    """Train and export a JSON model artifact without serialising Python objects."""
    x_train, x_test, y_train, y_test = make_dataset()
    scaler = StandardScaler()
    x_train_scaled = scaler.fit_transform(x_train)
    classifier = LogisticRegression(max_iter=2000, solver="lbfgs", random_state=RANDOM_STATE)
    classifier.fit(x_train_scaled, y_train)

    weights = classifier.coef_[0].astype(np.float32)
    bias = float(classifier.intercept_[0])
    probabilities = predict_from_parameters(
        x_test,
        scaler.mean_.astype(np.float32),
        scaler.scale_.astype(np.float32),
        weights,
        bias,
    )

    artifact: dict[str, Any] = {
        "model_name": "synthetic-risk-classifier",
        "model_version": "1.0.0",
        "task": "binary_classification",
        "dataset": "sklearn.make_classification (synthetic and reproducible)",
        "feature_count": FEATURE_COUNT,
        "feature_names": [f"feature_{index:02d}" for index in range(FEATURE_COUNT)],
        "classes": [0, 1],
        "baseline": {
            "mean": scaler.mean_.astype(np.float32).tolist(),
            "scale": scaler.scale_.astype(np.float32).tolist(),
            "weights": weights.tolist(),
            "bias": bias,
        },
        "training_metrics": {
            "accuracy": float(accuracy_score(y_test, probabilities >= 0.5)),
            "roc_auc": float(roc_auc_score(y_test, probabilities)),
            "test_examples": int(len(y_test)),
        },
        "quantized": None,
    }

    destination = Path(output_path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary = destination.with_suffix(destination.suffix + ".tmp")
    temporary.write_text(json.dumps(artifact, indent=2) + "\n", encoding="utf-8")
    temporary.replace(destination)
    return artifact
