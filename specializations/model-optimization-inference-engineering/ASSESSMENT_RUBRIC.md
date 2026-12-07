# Assessment Rubric - Model Optimization, Inference & End-to-End Engineering

## Overall grading

| Component | Weight | Passing evidence |
|---|---:|---|
| Concept checks and teach-back | 10% | Correct explanations of mechanisms and trade-offs |
| Practical labs | 20% | Executable artefacts, tests and reproducible records |
| Benchmark and optimisation study | 20% | Controlled comparison with quality and performance evidence |
| Serving and deployment | 20% | Valid API, failure handling, rollout and rollback evidence |
| Capstone and technical defence | 30% | Complete project artefacts and defensible decisions |
| **Total** | **100%** | **70% overall plus all mandatory gates** |

## Performance levels

| Criterion | 4 - Expert | 3 - Proficient | 2 - Developing | 1 - Incomplete |
|---|---|---|---|---|
| Theory | Explains assumptions, formal trade-offs and failure cases | Correctly explains main mechanisms | Partial or generic explanation | Major conceptual errors |
| Measurement | Reproducible workload, controls, raw data and tail analysis | Valid baseline and repeatable comparison | Missing controls or metrics | Unsupported speed claims |
| Model quality | Task metrics and subgroup/boundary checks | Acceptable quality preservation | Limited evaluation or unclear tolerance | Quality not evaluated |
| Optimisation | Selects changes from profiling evidence and explains costs | Applies valid technique and measures result | Applies technique without diagnosis | Technique incompatible or untested |
| Serving | Clear contract, bounded concurrency, validation and failure handling | Functional API with tests and telemetry | Partial service behaviour | Unreliable or unsafe interface |
| Deployment | Traceable release, safe rollout, rollback and access controls | Reproducible deployment and recovery plan | Incomplete release evidence | Cannot identify or recover deployed version |
| Operations | Defensible capacity, SLO, cost and incident model | Basic operations pack complete | Important assumptions missing | No operations plan |
| Communication | Precise, evidence-led and clear about uncertainty | Understandable and evidence-supported | Conclusions overstate evidence | Cannot explain result |

## Mandatory gates

A capstone cannot pass solely on weighted average if any gate fails:

1. **No fabricated evidence:** benchmark, hardware and cost results must be labelled measured, simulated or estimated.
2. **Correctness:** model outputs and API schema must be tested.
3. **Quality safety:** optimisation changes must be checked against an agreed task-specific tolerance.
4. **Reproducibility:** code, model and runtime versions must be identifiable.
5. **Security:** no committed credentials or non-public sensitive data.
6. **Rollback:** learner can identify the last known-good release and explain restoration.

## Advanced learner distinction

A senior or 9+ year practitioner should demonstrate more than implementation. The advanced distinction requires an architecture decision record, capacity reasoning, documented failure investigation, a cost or resource model and review of rejected alternatives. A reviewer should be able to challenge assumptions and trace the answer to evidence.
