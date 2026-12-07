# End-to-End Inference Serving: Project Walkthrough

This practicum makes the inference-serving reference application part of the public AI and Machine Learning Course website. It follows the same project from stakeholder design review to model training, quantisation, performance measurement, API serving, container packaging, tests, CI release and optional deployment.

## Project outcome

Build and explain a complete, CPU-first inference service. The deliverable is not only a model. It is a reproducible engineering package with a model artifact, a defined input contract, measurable quality and latency, an HTTP interface, container packaging, automated verification and a controlled release path.

The example uses a deterministic synthetic binary-classification task and scikit-learn logistic regression. It is intended to teach the inference lifecycle. It is not a validated domain model and must not be used to make decisions about real people, health, finance, employment or public services.

## Stakeholder design review

The specialization includes a five-perspective design simulation. The perspectives are machine-learning systems, inference performance, MLOps and platform engineering, instructional design, and production reliability and security.

The agreed design principles are:

1. Treat model quality, preprocessing, input contract, runtime representation and version as one release unit.
2. Measure workload behaviour before optimisation. Report latency distributions and throughput, not only a mean.
3. Include provenance, API contracts, automated tests, deployment checks, telemetry and rollback.
4. Teach through a repeatable pattern: practical situation, explanation, formal concepts, procedure, failure modes, extension and evidence.
5. Balance speed with security, reliability, privacy, capacity, cost and operational readiness.

**Review status:** this is a structured design simulation, not a claim that external reviewers were recruited or that a real committee meeting occurred. Read the [full design review](../../DESIGN_REVIEW.md).

## System architecture

```text
Synthetic data + fixed random seed
              |
              v
      StandardScaler
              |
              v
     LogisticRegression
              |
              v
       model.json artifact
              |
       +------+------+
       |             |
       v             v
    FP32 model   INT8 weights
       |             |
       |       dequantise to FP32
       |             |
       +------+------+
              |
              v
       ModelBundle / inference
              |
              v
          FastAPI app
              |
      +-------+--------+-----------+
      |                |           |
  health checks   prediction     metrics
                  single/batch
              |
              v
      Docker container image
              |
              v
      GitHub Container Registry
              |
       optional manual deploy
              |
              v
        configured Docker host
```

The API loads an inspectable JSON artifact rather than deserialising a Python pickle. Model loading, numeric inference, request schemas, HTTP route handling and request metrics are kept in separate modules.

## Model training and artifact contract

The training workflow generates synthetic data using a fixed seed, creates a held-out evaluation split, fits standardisation and logistic regression, and exports model parameters to JSON. No external dataset or pretrained model download is needed.

The service expects exactly 12 finite numeric features for each prediction. The same preprocessing contract must be applied during training and inference. The API rejects malformed feature vectors instead of silently accepting incomplete or non-finite inputs.

Source files:

- [Training implementation](../app/training.py)
- [Model loading and prediction](../app/model.py)
- [Training command](../scripts/train_model.py)
- [Portable model artifact format and validation](../app/model.py)

The generated artifact is written to `app/artifacts/model.json`. It is a build output and is not committed as a generated report.

## Quantisation experiment

The project compares an FP32 baseline with symmetric per-tensor INT8 weight-only quantisation. The scale is derived from the maximum absolute weight value divided by 127, and the zero point is zero. Bias and feature-standardisation parameters remain FP32.

The experiment compares held-out task metrics, including accuracy and ROC AUC, and reports probability error against the FP32 reference. A configurable quality gate can fail the experiment when the permitted accuracy drop is exceeded.

**Important performance limitation:** the demonstration dequantises INT8 weights back to FP32 before matrix multiplication. It demonstrates compact weight representation and numerical effects. It does not use an accelerated INT8 kernel and does not prove lower inference latency. Real INT8 acceleration requires a compatible runtime and hardware. Compare quality, storage and latency as separate measurements.

Source files:

- [Quantisation implementation](../app/quantization.py)
- [Quantisation experiment command](../scripts/quantization_experiment.py)
- [Quantisation tests](../tests/test_quantization.py)

Run the experiment:

```bash
python -m scripts.quantization_experiment --max-accuracy-drop 0.03
```

## Benchmarking and performance interpretation

The local model benchmark performs warm-up and then sequential inference requests. It reports mean, p50, p95, p99 and maximum latency, together with requests per second. Run FP32 and INT8 under the same host, Python version, warm-up, request count and power conditions.

The benchmark isolates model execution from HTTP and network overhead. It is not a concurrent HTTP load test. For service capacity planning, add concurrent traffic generation and observe queueing, saturation, timeouts, error rates and resource utilisation.

Reports are generated locally under `reports/`. No fixed speedup or latency result is claimed here because results depend on the machine and runtime used.

Source file: [Benchmark implementation](../scripts/benchmark.py).

Run a reproducible local sample:

```bash
python -m scripts.benchmark --warmup 200 --requests 2000
```

For the HTTP-level benchmark lab in the wider specialization, see [the HTTP benchmark lab](../../labs/benchmark_http.py).

## FastAPI service and API contract

The FastAPI application exposes the following endpoints:

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/health/live` | Confirm that the process is alive |
| GET | `/health/ready` | Confirm that the model artifact is loaded and usable |
| GET | `/v1/model` | Return model version, feature count and supported variants |
| POST | `/v1/predict` | Score one feature vector |
| POST | `/v1/predict/batch` | Score a batch of 1 to 128 feature vectors |
| GET | `/metrics` | Return request totals, errors and rolling latency summary |

The API supports FP32 and INT8 representation selection. Invalid requests receive validation errors. Readiness is distinct from liveness; the service returns HTTP 503 when the model artifact is unavailable.

Metrics are process-local and reset when the process restarts. A distributed deployment should replace or aggregate them through a monitoring stack such as Prometheus and OpenTelemetry.

Source files:

- [FastAPI routes and application lifecycle](../app/main.py)
- [Request and response schemas](../app/schemas.py)
- [Process-local request metrics](../app/metrics.py)
- [API tests](../tests/test_api.py)

Once the application is running, open the interactive OpenAPI documentation at `/docs`.

## Docker packaging and runtime hardening

The reference application includes a Dockerfile and Docker Compose configuration. The image creates the model during its build and serves it through the API. The runtime uses a non-root user, drops Linux capabilities and uses a read-only root filesystem. A health check verifies readiness.

Build and start the service:

```bash
docker compose up --build -d
```

Check service readiness:

```bash
curl --fail http://localhost:8000/health/ready
```

Open `http://localhost:8000/docs`, then stop the service:

```bash
docker compose down
```

Source files:

- [Dockerfile](../Dockerfile)
- [Docker Compose configuration](../docker-compose.yml)
- [Deployment Compose file](../deploy/compose.yml)
- [Docker ignore rules](../.dockerignore)

The container hardening choices improve the demonstration's default posture. They do not replace production authentication, network policy, TLS, secrets management, resource limits, vulnerability scanning or environment-specific security review.

## Automated tests and quality gates

The automated test suite covers:

- Model artifact loading and shape validation.
- FP32 and INT8 prediction behaviour.
- Input validation and invalid feature vectors.
- API liveness, readiness and unavailable-model behaviour.
- Model metadata, single predictions and batch predictions.
- Request metrics.
- The quantisation quality gate.

Run the checks locally:

```bash
ruff check app scripts tests
ruff format --check app scripts tests
pytest -q
```

Relevant files:

- [Test fixtures](../tests/conftest.py)
- [Model tests](../tests/test_model.py)
- [API tests](../tests/test_api.py)
- [Quantisation tests](../tests/test_quantization.py)

## CI, image release and deployment workflow

The inference-serving GitHub Actions workflow checks Python 3.11 and 3.12. It installs the application, runs Ruff lint and formatting checks, executes pytest, trains the model, runs the quantisation quality gate, benchmarks the variants, builds the Docker image and runs a container readiness smoke test.

On a successful push to `main`, the release job publishes the image to GitHub Container Registry (GHCR) with a mutable `latest` tag and an immutable commit-SHA tag. The immutable tag is preferred for controlled deployment because it identifies the exact source revision.

Expected image naming pattern:

```text
ghcr.io/collins-muchiri/ai-ml-course-complete/inference-serving:latest
ghcr.io/collins-muchiri/ai-ml-course-complete/inference-serving:sha-<commit>
```

Workflow files:

- [Inference-serving CI and image release](../../../../.github/workflows/inference-serving.yml)
- [Repository core CI](../../../../.github/workflows/ci.yml)
- [Optional manual SSH deployment workflow](../../../../.github/workflows/deploy-inference-serving.yml)

The optional deployment workflow is separate from image publication. It requires an explicitly configured Docker host and GitHub production-environment secrets:

| Secret | Purpose |
|---|---|
| `DEPLOY_HOST` | DNS name or IP address of the Docker host |
| `DEPLOY_USER` | SSH account with permission to run Docker Compose |
| `DEPLOY_SSH_KEY` | Private SSH key for that account |
| `GHCR_READ_TOKEN` | Token with read access to the container package |

The deployment workflow is manually triggered, receives an image tag, pulls the image, checks container health and attempts to restore the previous image if the new container fails its health check. It does not provision cloud infrastructure, DNS, TLS, firewall rules, backups or autoscaling. Those remain responsibilities of the target environment.

**Release status:** the main-branch inference-serving CI and image-release workflow completed successfully for the application merge. That confirms the configured automated checks and release workflow ran successfully. It does not mean the optional SSH deployment workflow was run or that a production host was deployed.

## Local setup

Requirements: Python 3.11 or 3.12.

macOS or Linux:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
python -m scripts.train_model
python -m scripts.quantization_experiment --max-accuracy-drop 0.03
python -m scripts.benchmark --warmup 200 --requests 2000
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
python -m scripts.train_model
python -m scripts.quantization_experiment --max-accuracy-drop 0.03
python -m scripts.benchmark --warmup 200 --requests 2000
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

From the application directory, the API documentation is available at `http://127.0.0.1:8000/docs`.

## Portfolio evidence checklist

A learner completing this practicum should be able to show:

- [ ] A reproducible training run and inspectable model artifact.
- [ ] A held-out quality comparison for FP32 and INT8 representations.
- [ ] A benchmark report with latency percentiles and throughput, including machine and runtime details.
- [ ] A clear explanation of why this INT8 demonstration is not accelerated INT8 inference.
- [ ] A functioning FastAPI service with valid and invalid request examples.
- [ ] Docker build, readiness check and container security configuration.
- [ ] Test output and CI workflow evidence.
- [ ] A release image tag linked to its source commit.
- [ ] A deployment plan that identifies required secrets, target responsibilities, health checks and rollback conditions.
- [ ] A record of limitations, risks and the next engineering improvements.

## Known limitations and next engineering steps

This is a teaching reference, not a production-ready inference platform. The dataset and classifier are synthetic; benchmark execution is local and sequential; INT8 weights are dequantised before matrix multiplication; metrics are process-local; the API has no authentication; and the deployment workflow expects an existing Docker host.

A sensible extension sequence is:

1. Add structured logs, request IDs and distributed tracing.
2. Add concurrent HTTP load tests and resource saturation measurements.
3. Export the model to ONNX and compare compatible CPU runtimes.
4. Test runtime-native quantisation on target hardware.
5. Add model checksums, signed provenance and an artifact registry.
6. Add authentication, rate limiting and request-size controls.
7. Deploy behind HTTPS with dashboards, alerts, documented SLOs and an incident runbook.

## Complete project documentation

- [Runnable reference application README](../README.md)
- [Engineering decisions and trade-offs](ENGINEERING_DECISIONS.md)
- [Specialist curriculum and learning outcomes](../../README.md)
- [Five-perspective stakeholder design review](../../DESIGN_REVIEW.md)
- [Specialist capstone specification](../../CAPSTONE.md)
