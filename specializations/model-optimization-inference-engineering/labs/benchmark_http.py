"""Small standard-library HTTP benchmark client for JSON inference APIs.

Teaching harness only. Send requests only to services you own or are
explicitly authorised to test.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import math
import statistics
import time
import urllib.error
import urllib.request
from collections import Counter
from typing import Any


def percentile(values: list[float], quantile: float) -> float | None:
    """Return a linearly interpolated percentile for quantile in [0, 1]."""
    if not values:
        return None
    if not 0 <= quantile <= 1:
        raise ValueError("quantile must be between 0 and 1")

    ordered = sorted(values)
    position = (len(ordered) - 1) * quantile
    lower = math.floor(position)
    upper = math.ceil(position)
    if lower == upper:
        return ordered[lower]
    fraction = position - lower
    return ordered[lower] + (ordered[upper] - ordered[lower]) * fraction


def send_request(
    url: str, payload: dict[str, Any], timeout: float
) -> dict[str, Any]:
    """Send one JSON POST request and return timing and status information."""
    body = json.dumps(payload).encode("utf-8")
    request = urllib.request.Request(
        url,
        data=body,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    started = time.perf_counter()
    status_code: int | None = None
    error: str | None = None

    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            response.read()
            status_code = response.status
    except urllib.error.HTTPError as exc:
        status_code = exc.code
        error = f"HTTP {exc.code}"
        exc.read()
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        error = str(exc)

    elapsed_ms = (time.perf_counter() - started) * 1000
    return {
        "latency_ms": elapsed_ms,
        "status_code": status_code,
        "success": status_code is not None and 200 <= status_code < 300,
        "error": error,
    }


def run_benchmark(
    url: str,
    payload: dict[str, Any],
    request_count: int = 100,
    concurrency: int = 4,
    timeout: float = 10.0,
) -> dict[str, Any]:
    """Run a bounded-concurrency test and summarise request observations."""
    if request_count < 1:
        raise ValueError("request_count must be at least 1")
    if concurrency < 1:
        raise ValueError("concurrency must be at least 1")
    if timeout <= 0:
        raise ValueError("timeout must be greater than 0")

    wall_started = time.perf_counter()
    observations: list[dict[str, Any]] = []

    with concurrent.futures.ThreadPoolExecutor(
        max_workers=concurrency
    ) as executor:
        futures = [
            executor.submit(send_request, url, payload, timeout)
            for _ in range(request_count)
        ]
        for future in concurrent.futures.as_completed(futures):
            observations.append(future.result())

    wall_seconds = time.perf_counter() - wall_started
    latencies = [row["latency_ms"] for row in observations]
    successes = sum(row["success"] for row in observations)
    status_counts = Counter(
        str(row["status_code"] or "no_response") for row in observations
    )

    return {
        "url": url,
        "requests": request_count,
        "concurrency": concurrency,
        "wall_time_seconds": wall_seconds,
        "successful_requests": successes,
        "failed_requests": request_count - successes,
        "error_rate": (request_count - successes) / request_count,
        "throughput_successful_rps": (
            successes / wall_seconds if wall_seconds else 0.0
        ),
        "latency_ms": {
            "mean": statistics.fmean(latencies) if latencies else None,
            "p50": percentile(latencies, 0.50),
            "p95": percentile(latencies, 0.95),
            "p99": percentile(latencies, 0.99),
            "max": max(latencies) if latencies else None,
        },
        "status_counts": dict(status_counts),
        "measurement_note": (
            "Client-observed wall-clock latency. Includes network and server "
            "time; excludes model quality and resource measurements."
        ),
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", required=True, help="JSON POST endpoint URL")
    parser.add_argument(
        "--payload",
        default="{}",
        help="JSON object sent as the request body",
    )
    parser.add_argument("--requests", type=int, default=100)
    parser.add_argument("--concurrency", type=int, default=4)
    parser.add_argument("--timeout", type=float, default=10.0)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    payload = json.loads(args.payload)
    if not isinstance(payload, dict):
        raise SystemExit("--payload must decode to a JSON object")

    result = run_benchmark(
        url=args.url,
        payload=payload,
        request_count=args.requests,
        concurrency=args.concurrency,
        timeout=args.timeout,
    )
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
