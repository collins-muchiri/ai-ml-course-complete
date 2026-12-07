# Practical Labs

## HTTP benchmark harness

The standard-library client sends concurrent JSON POST requests and reports client-observed p50, p95 and p99; mean and maximum latency; successful requests per second; error rate; and HTTP status counts.

Run from the repository root:

```bash
python specializations/model-optimization-inference-engineering/labs/benchmark_http.py --url http://127.0.0.1:8000/predict --payload '{"features":[0.2,0.7,1.1]}' --requests 200 --concurrency 8
```

On Windows PowerShell, place the command on one line or use PowerShell backticks for line continuation.

Run offline unit tests:

```bash
python -m unittest discover -s specializations/model-optimization-inference-engineering/labs -p "test_*.py"
```

The target service must be one you own or have permission to test. Start with low request counts. This harness does not provide open-loop request scheduling, distributed load generation, token-level streaming measurement, GPU profiling, model quality evaluation or production-grade result storage. Use specialist tools when those capabilities are needed.
