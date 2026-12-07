# Module 09 - Production Operations, Capacity and Advanced Systems Design

**Estimated time:** 8 hours | **Prerequisites:** Modules 01-08  
**Deliverable:** Architecture decision record, capacity plan and operational runbook

## Optimisation does not end at deployment

A service can pass a benchmark and still fail because workload changes, users arrive in bursts, model versions drift, hardware is throttled, dependencies fail or cost grows faster than demand. Operations turns a one-time result into a system that can be understood and maintained.

## Service-level objectives

An SLO is a measurable reliability or performance target over a defined time window. Examples include p95 request latency below a threshold for a stated request class; a percentage of successful requests over a rolling period; a maximum error or timeout rate; freshness of a batch scoring output; and bounded cost per successful prediction or generated token.

An SLO must identify population, measurement boundary, time window and exclusions. Avoid one SLO for a heterogeneous service if short and long requests behave very differently.

An error budget expresses allowed unreliability under the SLO. It provides a basis for deciding when to slow feature releases and focus on reliability.

## Capacity planning

Capacity planning begins with expected workload: average and peak arrival rate; burst duration and seasonality; payload size and sequence length; output size and request mix; target latency distribution; redundancy and failure assumptions; expected scale-out time; and headroom for recovery and maintenance.

A maximum-throughput test is not a capacity plan. A production target should leave room for bursts, noisy workloads, failure of an instance and autoscaling delay. Re-measure after model, runtime or hardware changes.

## Cost per successful request

Include more than compute hourly rate. Account for instance uptime, idle capacity, storage, network, data transfer, model loading, retries, failed requests and monitoring.

Cost per successful request = total serving cost over the window / successful requests in the same window.

For LLMs, cost per generated token or successful task may be useful. State whether costs include prompt tokens, output tokens, cache use and idle capacity. Do not compare costs from different regions or pricing dates without explaining differences.

## Incident diagnosis

1. Confirm user impact and current SLO status.
2. Determine whether failure is global, regional, tenant-specific or limited to a request class.
3. Check deployment changes, model version, traffic, queue, errors and resource saturation.
4. Compare runtime and model metrics with the previous known-good version.
5. Roll back or shed load when risk outweighs continued diagnosis.
6. Preserve logs, traces and request metadata under applicable retention policy.
7. Complete a blameless review with causal timeline and corrective actions.

Avoid automatically retraining because a drift metric crossed a threshold. Validate that the shift is real, relevant and not caused by a broken upstream pipeline or instrumentation change.

## Advanced serving architectures

- **Data parallelism:** run multiple model replicas and distribute requests.
- **Tensor parallelism:** partition operations across devices to fit or accelerate large models.
- **Pipeline parallelism:** place groups of layers on different devices.
- **Expert parallelism:** distribute mixture-of-experts components.
- **Context parallelism:** distribute long-context computation where supported.
- **Disaggregated prefill/decode:** separate prompt processing from token generation.
- **Model routing:** choose among models or endpoints based on task, quality, latency, cost or availability.
- **Multi-tenant scheduling:** isolate or fairly allocate compute across users and priorities.

Each adds communication, scheduling, operational complexity and failure modes. Start with the simplest architecture that meets the workload objective.

## Advanced learner review

Experienced learners should defend the unit of capacity (requests, tokens, records, jobs or concurrent sequences); benchmark assumptions; cost and latency effects of prioritisation; effect of hardware failure on capacity; data and model compatibility during rollback; privacy and governance implications of routing or mirroring; reason to introduce or reject distributed serving; and technical debt and skills needed for the runtime.

A staff-level design is an explicit argument connecting workload, constraints, architecture, evidence and operating model, not a list of infrastructure components.

## Beginner explanation

A benchmark is a photograph of how a system behaved during one test. Operations is the process of making sure it continues to behave acceptably when demand, data, people and infrastructure change.

## Practical lab

1. Write an SLO for the API built in Module 07.
2. Create a workload forecast with average, peak and burst assumptions.
3. Estimate capacity with headroom and failure assumptions.
4. Create a cost-per-successful-request model using labelled assumptions.
5. Simulate an incident: elevated p95, model error increase, dependency failure or resource exhaustion.
6. Write a runbook with detection, diagnosis, mitigation, rollback and post-incident actions.
7. Complete an architecture decision record for current deployment and one alternative.

## Assessment

1. How is an SLO different from a benchmark result?
2. Why should a service not normally operate at observed maximum throughput?
3. What information is required for a cost-per-request calculation?
4. Why is automatic retraining an unsafe response to every drift alarm?
5. What new risks do distributed inference architectures introduce?

**Submission:** SLO sheet, capacity table, cost model, incident runbook and architecture decision record.

## Further resources

- [vLLM documentation](https://docs.vllm.ai/en/latest/)
- [NVIDIA TensorRT performance measurement](https://docs.nvidia.com/deeplearning/tensorrt/10.x.x/performance/measurement-techniques.html)
- [MLOps Zoomcamp](https://github.com/DataTalksClub/mlops-zoomcamp)
- [Full Stack Deep Learning](https://fullstackdeeplearning.com/course/)
