# Specialist Capstone - Optimise, Deploy and Operate an Inference System

## Purpose

Take a trained model from a reproducible baseline to an optimised and operable inference system. Select a real workload, define its service objective, test an optimisation and prove that quality and reliability remain acceptable.

This is not a speed contest. A result that improves latency but violates quality, request contract or security requirements is a failed release.

## Choose one track

### Track A - Compact predictive service

Use a tabular classifier or regressor. Scenarios include stockout-risk classification for a synthetic supply network, equipment fault triage, service demand forecasting or queue-priority prediction. Use public or synthetic data only.

Required work:
- Train and evaluate a baseline model.
- Package preprocessing and model artefacts together.
- Provide a JSON inference API.
- Compare at least one valid optimisation, such as ONNX Runtime, compilation, lower precision or a smaller distilled model.
- Measure p50, p95, p99, throughput, errors, load time and memory.
- Verify prediction quality on a held-out evaluation set.
- Provide a container or reproducible environment.
- Demonstrate controlled release and rollback.

### Track B - LLM inference service

Use a small language model with a licence permitting the intended use, or an approved hosted endpoint. Check hardware, storage and model terms before downloading weights.

Required work:
- Document model, tokenizer, licence and runtime versions.
- Define prompt and output workload distributions.
- Measure TTFT, inter-token latency, output tokens per second, request throughput, memory and errors where exposed.
- Evaluate at least one serving configuration or optimisation.
- Test quality and safety on a stable task set.
- Document concurrency, context, output token limit and cache settings.
- Provide an API, deployment plan, operations runbook and rollback criteria.

A CPU-only or hosted route is acceptable if GPU compute is unavailable. Distinguish local measurements, hosted measurements and simulations.

## Mandatory project artefacts

1. Problem and workload brief: target user, task, request distribution, constraints and service objective.
2. Model card: model purpose, limitations, training-data statement, evaluation scope, licence and intended use.
3. Baseline record: model and runtime versions, hardware, data, environment, benchmark method and raw results.
4. Experiment log: each change, hypothesis, evidence, quality effect and decision.
5. Optimised artefact: exported, quantised, compiled or otherwise modified model where appropriate.
6. Inference API: documented request/response contract, validation and failure handling.
7. Test suite: correctness, boundary, regression, failure and security tests appropriate to the project.
8. Benchmark report: p50/p95/p99 or LLM token metrics, throughput, errors, memory and cost assumptions.
9. Deployment record: environment, version, configuration, release approval, smoke test and rollback evidence.
10. Operations pack: SLO, metric specification, alert policy, incident runbook and capacity assumptions.
11. Architecture decision record: chosen approach, rejected alternatives, constraints and known trade-offs.
12. Technical defence: a 10-15 minute presentation or written review answering questions about evidence and limitations.

## Experimental rules

- Freeze the workload and evaluation set before comparing variants.
- Keep the baseline available and identifiable.
- Change one major variable at a time where possible.
- Run repeated trials and report the percentile method.
- Separate cold-start from warm steady-state results.
- Report failures and outliers rather than silently dropping them.
- Use the same hardware and runtime conditions unless hardware is the variable.
- Record seeds and software versions.
- Never fabricate hardware, cost or speedup results.
- State whether a result is measured, simulated or estimated from an external benchmark.
- Do not publish sensitive data, credentials, non-public weights or restricted datasets.

## Acceptance gates

Agree numerical thresholds before the final experiment. At minimum:

- **Correctness:** API follows the declared schema and produces valid outputs.
- **Quality:** optimised model remains within a predeclared task-specific tolerance against baseline.
- **Performance:** report demonstrates a measured change in at least one objective without hiding other regressions.
- **Reliability:** tests cover invalid inputs, timeouts or controlled failures, and a recovery path is defined.
- **Reproducibility:** another learner can recreate the environment and benchmark method.
- **Security:** no secrets or private data are committed; service has appropriate input and access controls.
- **Operations:** an engineer can identify the active model version, inspect health and follow rollback instructions.

Do not use a universal 2x speedup target. A meaningful improvement depends on baseline, workload, hardware and objective. A valid engineering conclusion may be to reject an optimisation.

## Milestones

| Milestone | Evidence |
|---|---|
| 1. Scope | Problem brief, constraints and SLO |
| 2. Baseline | Model card, environment, quality and performance baseline |
| 3. Optimisation | Controlled experiments |
| 4. Service | API, tests and benchmark |
| 5. Release | Deployment record, rollout and rollback |
| 6. Operations | SLO, capacity, cost model and runbook |
| 7. Defence | Architecture record and evidence-led review |

## Peer review prompts

- Is the workload representative of the described users and request patterns?
- Are measurement boundaries and percentile calculations explicit?
- Does quality evaluation reflect the cost of a wrong prediction?
- Is the optimisation supported by actual runtime and hardware?
- Are model and preprocessing versions coupled?
- What happens when traffic doubles, a dependency fails or the new release must be rolled back?
- Which assumptions are least certain, and what experiment would reduce that uncertainty?
