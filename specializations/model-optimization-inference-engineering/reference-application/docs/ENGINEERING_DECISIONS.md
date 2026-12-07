# Engineering Decisions

## ADR-001: A small deterministic model is the default

**Decision:** Train a binary logistic-regression model on generated synthetic data.

**Reason:** Reproducibility, offline operation, CPU compatibility and fast CI are more important for the starter application than model size or benchmark prestige.

**Trade-off:** The model is representative of the serving lifecycle, not a meaningful domain model. Replace it only with licensed, validated data and a documented model card.

## ADR-002: Export model parameters as JSON

**Decision:** Store numeric parameters in a JSON artifact and validate their dimensions during load.

**Reason:** JSON is inspectable and does not invoke Python object deserialisation.

**Trade-off:** JSON is not an efficient production format for large tensors. Use a governed format and artifact registry for larger models.

## ADR-003: Evaluate INT8 weight quantisation separately from speed

**Decision:** Implement symmetric per-tensor weight-only quantisation and dequantise to FP32 for reference inference.

**Reason:** This isolates the numerical and representation changes without adding hardware-specific dependencies.

**Trade-off:** It is not an accelerated INT8 runtime. End-to-end speed must be measured with supported low-precision kernels on target hardware.

## ADR-004: Keep the HTTP interface thin

**Decision:** Keep model execution, schemas, metrics and route handling in separate modules.

**Reason:** This permits model tests without HTTP and API tests without external model downloads.

**Trade-off:** The sample does not include multi-process model registries, distributed queues or GPU worker pools.

## ADR-005: Publish images before optional deployment

**Decision:** CI publishes commit-SHA and latest image tags to GHCR. Deployment is a separate manual workflow.

**Reason:** No cloud provider, environment or deployment credentials were specified. Publishing a tested artifact is safe to automate; production deployment requires an explicitly configured target.

**Trade-off:** The operator must configure a Docker host and deployment secrets before the manual CD workflow can run.
