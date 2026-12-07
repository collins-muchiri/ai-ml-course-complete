# Module 07 - Production Serving Systems and API Engineering

**Estimated time:** 10 hours | **Prerequisites:** Modules 01-06, basic HTTP and Python  
**Deliverable:** Tested, load-measured model inference API

## From a model function to a service

A model function accepts input and returns a prediction. A production service must also handle malformed requests, concurrent callers, slow dependencies, process restarts, overload, security, versioning and observability.

A robust service has a stable contract and predictable failure behaviour. It does not promise every request will succeed; it makes success, overload and failure measurable and manageable.

## API contract

Define endpoint path and method; request and response schema; required, optional and prohibited fields; validation and error codes; model and preprocessing version; timeout and maximum payload; authentication and authorisation; idempotency and retry behaviour; rate limit and concurrency policy.

Validate inputs before they reach the model. Reject unbounded payloads and unexpected content types. Do not expose implementation details or sensitive stack traces in client-facing errors.

## Process and concurrency model

A deployment may run one or more processes, threads or asynchronous handlers. The model may be loaded once per worker or shared through a runtime. Large model copies per process can multiply memory consumption. Thread-safe inference, device context, batching and memory ownership must be understood for the selected framework.

Set explicit concurrency limits. An unbounded queue converts overload into a growing latency problem. Under overload, return a controlled response or apply a documented queue policy. Use timeouts at each boundary.

## Reliability patterns

- **Readiness:** indicates whether an instance can safely accept traffic.
- **Liveness:** indicates whether the process is alive and able to make progress.
- **Graceful shutdown:** stops new requests and drains or cancels work according to policy.
- **Backpressure:** slows or rejects new work when downstream components cannot keep up.
- **Circuit breaker:** stops repeated calls to a failing dependency for a recovery period.
- **Retry:** repeats a request only when safe and useful. Avoid retry storms.
- **Bulkhead:** isolates resource pools so one workload cannot consume everything.
- **Fallback:** provides an alternative when the primary service is unavailable. Do not silently return a lower-quality result without labelling it.

## Observability

Collect metrics for request count, status, latency distribution, queue depth, timeouts, active requests, model version, runtime version and resource utilisation. For LLMs, record tokens in/out, TTFT, ITL, batch behaviour and cache use where available.

Use request identifiers to connect logs and traces. Avoid logging secrets, authentication tokens, private prompts, personal identifiers or entire input records. Aggregate or redact fields before exporting telemetry.

## Deployment patterns

- **Rolling deployment:** replace instances progressively.
- **Blue-green:** run a new deployment beside the existing one, then shift traffic.
- **Canary:** send a small portion of traffic to the new version and increase after checks.
- **Shadow:** duplicate traffic to a candidate without returning its output to the client.

Shadow traffic consumes real compute and may expose data to another path. Ensure governance rules permit it.

## Security and governance

Consider authentication, least privilege, network restrictions, dependency scanning, image provenance, secrets management, input size controls, prompt injection for LLM systems, denial-of-service patterns and model access policy.

The model package, runtime image, data and configuration need versioned provenance. Keep non-public model weights and data out of public repositories. Never commit credentials or real sensitive records to course labs.

## Beginner explanation

A trained model is the engine, but an API is the vehicle around it. The vehicle needs brakes, indicators, seatbelts, a dashboard and a way to respond when the engine fails. Production engineering makes the model usable and safe for other systems and people.

## Advanced extension

- Produce a failure-mode and effects analysis for the service.
- Define availability and latency SLOs with a measurement window and exclusions.
- Evaluate overload, retry amplification and queue growth.
- Design isolation across tenants and priorities.
- Explain rollback when model schema, feature pipeline and API versions are coupled.
- Define a model supply-chain policy covering artefact provenance, dependency pinning and vulnerability response.

## Practical lab

1. Implement a small FastAPI or equivalent JSON inference endpoint.
2. Load the model once per worker and expose health and readiness endpoints.
3. Validate request structure and return typed errors.
4. Add request timing and model-version telemetry.
5. Test valid, invalid, oversized and failure cases.
6. Load test with the course HTTP benchmark script.
7. Write a deployment and rollback checklist.

The core lab runs locally. Containerisation and a hosted service are optional extensions.

## Assessment

1. Why can an unbounded queue make a service less reliable?
2. Distinguish readiness and liveness.
3. Why are retries dangerous when a service is saturated?
4. What is the difference between canary and shadow deployment?
5. Which input fields should not be written to ordinary application logs?

**Submission:** API contract, implementation, tests, benchmark output, security checklist and rollback plan.

## Further resources

- [FastAPI documentation](https://fastapi.tiangolo.com/)
- [Full Stack Deep Learning](https://fullstackdeeplearning.com/course/)
- [MLOps Zoomcamp](https://github.com/DataTalksClub/mlops-zoomcamp)
- [Microsoft Learn: safe rollout for online endpoints](https://learn.microsoft.com/en-us/azure/machine-learning/how-to-safely-rollout-online-endpoints?view=azureml-api-2)
