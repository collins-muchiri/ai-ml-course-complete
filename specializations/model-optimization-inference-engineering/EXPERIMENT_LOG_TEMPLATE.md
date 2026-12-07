# Model Optimisation Experiment Log

## Experiment identity
- Experiment ID:
- Date:
- Owner:
- Model and checksum:
- Runtime and version:
- Hardware:
- Operating system:
- Source commit:

## Hypothesis
What bottleneck do you expect this change to address, and what evidence supports the diagnosis?

## Workload
- Input distribution:
- Prompt/output distribution where applicable:
- Request count:
- Concurrency or arrival rate:
- Warm-up:
- Timing boundary:
- Timeout:
- Evaluation set:

## Change
Describe one major change where possible: precision, compiler, runtime, batch limit, cache, kernel, hardware or model architecture.

## Results

| Metric | Baseline | Candidate | Difference | Measurement method |
|---|---:|---:|---:|---|
| Task quality | | | | |
| p50 latency | | | | |
| p95 latency | | | | |
| p99 latency | | | | |
| Throughput | | | | |
| Peak memory | | | | |
| Error rate | | | | |
| Cost per success | | | | |

## Interpretation
- Did the hypothesis hold?
- Did the bottleneck move?
- Which result is uncertain?
- What failed or regressed?
- Is the candidate acceptable under the predeclared tolerance?

## Decision
Promote / Reject / Repeat / Test on another target

## Reproduction instructions
Provide environment setup, exact commands and artefact locations.
