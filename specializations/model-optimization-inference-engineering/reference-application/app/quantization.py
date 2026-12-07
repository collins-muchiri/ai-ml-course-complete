"""Educational symmetric per-tensor INT8 weight quantisation."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import numpy as np
from sklearn.metrics import accuracy_score, roc_auc_score

from app.training import make_dataset, predict_from_parameters


def quantize_model(
    model_path: str | Path,
    report_path: str | Path | None = None,
) -> dict[str, Any]:
    """Add an INT8 weight-only representation and evaluate it on held-out data.

    The bias and standardisation vectors remain FP32. This experiment measures
    numerical quality and representation size; the serving implementation
    dequantises weights to FP32 and therefore does not claim INT8 kernel speedups.
    """
    source = Path(model_path)
    artifact = json.loads(source.read_text(encoding="utf-8"))
    baseline = artifact["baseline"]
    weights = np.asarray(baseline["weights"], dtype=np.float32)
    max_abs = float(np.max(np.abs(weights)))
    weight_scale = max_abs / 127.0 if max_abs > 0 else 1.0
    quantized_weights = np.clip(np.rint(weights / weight_scale), -127, 127).astype(np.int8)

    artifact["quantized"] = {
        "method": "symmetric per-tensor weight-only INT8",
        "weights_int8": quantized_weights.tolist(),
        "weight_scale": float(weight_scale),
        "bias": float(baseline["bias"]),
        "zero_point": 0,
        "notes": (
            "Educational reference representation. Standardisation and bias remain "
            "FP32; serving dequantises weights before matrix multiplication."
        ),
    }

    _, x_test, _, y_test = make_dataset()
    mean = np.asarray(baseline["mean"], dtype=np.float32)
    standard_scale = np.asarray(baseline["scale"], dtype=np.float32)
    baseline_probabilities = predict_from_parameters(
        x_test, mean, standard_scale, weights, float(baseline["bias"])
    )
    dequantized_weights = quantized_weights.astype(np.float32) * weight_scale
    quantized_probabilities = predict_from_parameters(
        x_test, mean, standard_scale, dequantized_weights, float(baseline["bias"])
    )

    baseline_accuracy = float(accuracy_score(y_test, baseline_probabilities >= 0.5))
    quantized_accuracy = float(accuracy_score(y_test, quantized_probabilities >= 0.5))
    baseline_auc = float(roc_auc_score(y_test, baseline_probabilities))
    quantized_auc = float(roc_auc_score(y_test, quantized_probabilities))
    report: dict[str, Any] = {
        "model_name": artifact["model_name"],
        "model_version": artifact["model_version"],
        "method": artifact["quantized"]["method"],
        "test_examples": int(len(y_test)),
        "baseline": {
            "accuracy": baseline_accuracy,
            "roc_auc": baseline_auc,
            "weight_bytes_fp32": int(weights.nbytes),
        },
        "quantized": {
            "accuracy": quantized_accuracy,
            "roc_auc": quantized_auc,
            "weight_bytes_int8": int(quantized_weights.nbytes),
            "weight_scale": float(weight_scale),
        },
        "quality_delta": {
            "accuracy_drop": baseline_accuracy - quantized_accuracy,
            "roc_auc_drop": baseline_auc - quantized_auc,
            "mean_absolute_probability_error": float(
                np.mean(np.abs(baseline_probabilities - quantized_probabilities))
            ),
            "max_absolute_probability_error": float(
                np.max(np.abs(baseline_probabilities - quantized_probabilities))
            ),
        },
        "interpretation": (
            "Weight storage is reduced from 4 bytes to 1 byte per coefficient. "
            "This is not a measured end-to-end latency improvement."
        ),
    }

    temporary = source.with_suffix(source.suffix + ".tmp")
    temporary.write_text(json.dumps(artifact, indent=2) + "\n", encoding="utf-8")
    temporary.replace(source)
    if report_path is not None:
        destination = Path(report_path)
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return report
