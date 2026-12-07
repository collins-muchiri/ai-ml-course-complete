"""Benchmark local model execution without HTTP/network measurement noise."""

from __future__ import annotations

import argparse
import json
import platform
import statistics
import time
from pathlib import Path
from typing import Any

import numpy as np

from app.model import ModelBundle
from app.training import make_dataset


def percentile(values: list[float], quantile: float) -> float:
    ordered = sorted(values)
    index = max(0, min(len(ordered) - 1, int(np.ceil(quantile * len(ordered)) - 1)))
    return float(ordered[index])


def benchmark_variant(
    bundle: ModelBundle,
    variant: str,
    inputs: np.ndarray,
    warmup: int,
    requests: int,
) -> dict[str, Any]:
    for index in range(warmup):
        bundle.predict_proba(inputs[index % len(inputs)], variant=variant)

    latencies_ms: list[float] = []
    started_all = time.perf_counter()
    for index in range(requests):
        features = inputs[index % len(inputs)]
        started = time.perf_counter_ns()
        bundle.predict_proba(features, variant=variant)
        latencies_ms.append((time.perf_counter_ns() - started) / 1_000_000)
    elapsed_seconds = time.perf_counter() - started_all

    return {
        "variant": variant,
        "requests": requests,
        "elapsed_seconds": round(elapsed_seconds, 6),
        "latency_ms": {
            "mean": round(statistics.fmean(latencies_ms), 4),
            "p50": round(percentile(latencies_ms, 0.50), 4),
            "p95": round(percentile(latencies_ms, 0.95), 4),
            "p99": round(percentile(latencies_ms, 0.99), 4),
            "max": round(max(latencies_ms), 4),
        },
        "throughput_requests_per_second": round(requests / elapsed_seconds, 2),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", type=Path, default=Path("app/artifacts/model.json"))
    parser.add_argument("--warmup", type=int, default=200)
    parser.add_argument("--requests", type=int, default=2000)
    parser.add_argument("--output", type=Path, default=Path("reports/benchmark.json"))
    args = parser.parse_args()
    if args.warmup < 0 or args.requests < 1:
        parser.error("--warmup must be non-negative and --requests must be positive")

    bundle = ModelBundle.load(args.model)
    _, x_test, _, _ = make_dataset()
    results = [
        benchmark_variant(bundle, variant, x_test, args.warmup, args.requests)
        for variant in bundle.variants
    ]
    report = {
        "model": bundle.metadata(),
        "benchmark_type": "local in-process model execution",
        "environment": {
            "python": platform.python_version(),
            "platform": platform.platform(),
            "numpy": np.__version__,
        },
        "method": {
            "warmup_requests": args.warmup,
            "measured_requests_per_variant": args.requests,
            "input_shape": [1, bundle.feature_count],
            "note": (
                "Single-process sequential benchmark. Not a concurrent load test. "
                "Compare runs on the same host and software environment."
            ),
        },
        "results": results,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
