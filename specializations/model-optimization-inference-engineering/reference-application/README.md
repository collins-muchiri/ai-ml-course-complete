# Practical Inference-Serving Application

A runnable, CPU-first engineering project for the Model Optimization, Inference and End-to-End Engineering specialization. It covers model training and export, quantisation, benchmarking, FastAPI model serving, Docker packaging, automated testing and CI/CD.

The synthetic classifier is a learning artefact. It is not suitable for real decisions about people, health, finance, employment or public services.

## What is included

- Reproducible scikit-learn binary classifier with a portable JSON artifact.
- FP32 baseline and symmetric per-tensor INT8 weight-only variant.
- Held-out accuracy, ROC AUC and probability-error comparison.
- Local benchmark with warm-up, mean, p50, p95, p99 latency and throughput.
- FastAPI endpoints for liveness, readiness, metadata, single prediction, batch prediction and metrics.
- Dockerfile and Compose configuration using a non-root user and read-only root filesystem.
- Offline unit and API tests with deterministic fixtures.
- GitHub Actions for Python 3.11 and 3.12, Ruff, tests, Docker smoke test and GHCR publication.
- Optional manual SSH deployment workflow with health verification and previous-image rollback.

## Architecture

    Training script
        |
        v
    Synthetic dataset -> StandardScaler -> LogisticRegression
        |
        v
    Portable model.json
        |
        +---- FP32 weights ----------------------+
        |                                        |
        +---- INT8 quantisation experiment       |
                 |                               |
                 v                               v
             INT8 weights                 ModelBundle
                                                  |
                                                  v
                                          FastAPI application
                                                  |
                         +------------------------+---------------------+
                         |                        |                     |
                      /health                 /v1/predict          /metrics
                                               /v1/predict/batch
                                               /v1/model
                                                  |
                                                  v
                                         Docker image -> GHCR
                                                  |
                                                  v
                                       Configured Docker host

The API loads a JSON artifact rather than a Python pickle. Model loading, numerical inference, HTTP schemas and request metrics are kept in separate modules.

## Design choices and limitations

### Model

A logistic-regression model is trained on a synthetic dataset generated with a fixed random seed. There are no external model or dataset downloads. The held-out split is deterministic so quality experiments can be reproduced.

### Quantisation

The experiment applies symmetric per-tensor weight-only INT8 quantisation. The scale is max(abs(weights)) / 127 and the zero point is zero. The bias and feature standardisation vectors remain FP32.

Important: the demonstration inference path dequantises INT8 weights to FP32 before matrix multiplication. It demonstrates numerical error and compressed weight representation, but does not provide an accelerated INT8 kernel or prove lower end-to-end latency. Real acceleration requires compatible runtime kernels and hardware, such as ONNX Runtime or TensorRT. Report quality, storage and latency independently.

### Benchmark

The local benchmark isolates model execution from HTTP and network overhead. It is sequential, not a concurrent load test. Compare variants on the same host, Python version, CPU power mode, warm-up and request count. Production capacity planning needs a concurrent HTTP load test under a realistic workload.

### API and operations

Inputs must contain exactly 12 finite numeric features. Batch requests are limited to 128 rows. Readiness is separate from liveness, and the service returns HTTP 503 if its model artifact is unavailable. Metrics are process-local and reset on restart; replace or aggregate them with Prometheus/OpenTelemetry for distributed deployment.

## Run locally

Requirements: Python 3.11 or 3.12.

From this directory:

    python -m venv .venv
    source .venv/bin/activate
    python -m pip install --upgrade pip
    python -m pip install -e ".[dev]"

On Windows PowerShell:

    .venv\Scripts\Activate.ps1

Train the model, run the INT8 experiment and benchmark:

    python -m scripts.train_model
    python -m scripts.quantization_experiment --max-accuracy-drop 0.03
    python -m scripts.benchmark --warmup 200 --requests 2000

The model is written to app/artifacts/model.json. Reports are written to reports/. Generated outputs should not be committed.

Start the API:

    uvicorn app.main:app --reload --host 127.0.0.1 --port 8000

Open /docs for the interactive OpenAPI interface. Stop the server with Ctrl+C.

## API reference

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /health/live | Process liveness |
| GET | /health/ready | Model readiness |
| GET | /v1/model | Model version, feature count and supported variants |
| POST | /v1/predict | Single prediction |
| POST | /v1/predict/batch | Batch prediction, 1 to 128 rows |
| GET | /metrics | Request totals, errors and rolling latency summary |

Example single prediction request:

    {
      "model": "fp32",
      "features": [0.1, -0.3, 0.4, 0.2, -0.1, 0.5, 0.7, -0.2, 0.3, 0.1, -0.4, 0.2]
    }

Use model = int8 to select the quantised representation. Each request contains exactly 12 finite values.

Example batch request:

    {
      "model": "int8",
      "inputs": [
        [0.1, -0.3, 0.4, 0.2, -0.1, 0.5, 0.7, -0.2, 0.3, 0.1, -0.4, 0.2],
        [0.0, 0.2, 0.1, -0.2, 0.3, 0.1, -0.1, 0.4, 0.2, 0.0, 0.1, -0.3]
      ]
    }

## Tests and quality gates

    ruff check app scripts tests
    ruff format --check app scripts tests
    pytest -q

The tests cover model loading and validation, FP32 and INT8 inference, invalid features, readiness, metadata, single and batch API calls, metrics and a quantisation quality gate.

## Docker

Build and run:

    docker compose up --build -d

Check readiness:

    curl --fail http://localhost:8000/health/ready

Open http://localhost:8000/docs and stop the container with:

    docker compose down

The image trains and quantises the model during build. It runs as a non-root user, drops Linux capabilities, uses a read-only root filesystem and exposes port 8000.

## CI and image publication

The inference-serving workflow runs on pull requests and pushes to main when the application or its workflow changes. It tests Python 3.11 and 3.12, checks Ruff lint and formatting, runs pytest, trains and quantises the model, benchmarks both variants and builds a container that must pass its readiness probe.

After a successful push to main, the workflow publishes latest and commit-SHA tags to GitHub Container Registry:

    ghcr.io/collins-muchiri/ai-ml-course-complete/inference-serving:latest

Prefer the immutable sha-<commit> tag for deployments so each running image can be traced to its source revision.

## Optional deployment to a Docker host

The manual deployment workflow uses SSH and Docker Compose. Configure these GitHub production-environment secrets:

- DEPLOY_HOST: DNS name or IP address of the Docker host.
- DEPLOY_USER: SSH user permitted to run Docker Compose.
- DEPLOY_SSH_KEY: private SSH key for the deployment user.
- GHCR_READ_TOKEN: GitHub token with read:packages access to the container image.

The host needs Docker Engine, the Docker Compose plugin, curl and network access to GHCR. Restrict SSH access, store the key only in GitHub Secrets and protect the production environment with reviewers.

Run the Deploy Inference Serving API workflow manually and supply an image tag. It downloads the deployment Compose file from main, pulls the requested image, checks container health and attempts to restore the previous image if the new container does not become healthy.

The workflow does not create cloud infrastructure or configure DNS, TLS, firewall rules, backups or autoscaling. Those remain deployment-environment responsibilities. Terminate public traffic through an HTTPS reverse proxy or load balancer. Do not expose this unauthenticated demonstration API to sensitive workloads.

## Practical extensions

1. Add request IDs, structured JSON logs and OpenTelemetry tracing.
2. Add concurrent HTTP load testing and measure saturation, timeouts and error rate.
3. Export to ONNX and compare ONNX Runtime CPU execution with the NumPy path.
4. Add runtime-native INT8 quantisation and measure real target-hardware latency.
5. Add model signatures, checksums, artifact-registry metadata and rollback tests.
6. Add authentication, rate limiting, request-size limits and per-client quotas.
7. Deploy behind HTTPS, add dashboards and alerting, then conduct controlled load tests.
