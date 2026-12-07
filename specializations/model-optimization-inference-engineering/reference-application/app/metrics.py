"""Thread-safe in-process request metrics for a single service worker."""

from __future__ import annotations

import math
import threading
from collections import deque
from typing import Any


class ServiceMetrics:
    """Track request totals and a bounded rolling latency window."""

    def __init__(self, window_size: int = 2000) -> None:
        self._lock = threading.Lock()
        self._requests_total = 0
        self._errors_total = 0
        self._latencies_ms: deque[float] = deque(maxlen=window_size)

    def record(self, latency_ms: float, failed: bool) -> None:
        with self._lock:
            self._requests_total += 1
            if failed:
                self._errors_total += 1
            self._latencies_ms.append(max(0.0, float(latency_ms)))

    def snapshot(self) -> dict[str, Any]:
        with self._lock:
            latencies = sorted(self._latencies_ms)
            requests_total = self._requests_total
            errors_total = self._errors_total
        if latencies:
            p95_index = max(0, math.ceil(0.95 * len(latencies)) - 1)
            average = sum(latencies) / len(latencies)
            p95 = latencies[p95_index]
        else:
            average = 0.0
            p95 = 0.0
        return {
            "requests_total": requests_total,
            "errors_total": errors_total,
            "latency_window_size": len(latencies),
            "average_latency_ms": round(average, 4),
            "p95_latency_ms": round(p95, 4),
        }
