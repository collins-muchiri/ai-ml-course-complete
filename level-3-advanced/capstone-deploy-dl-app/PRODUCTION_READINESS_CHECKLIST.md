# Deep-Learning Capstone III: Production Readiness Checklist

Use this checklist alongside the capstone README. It turns the deployment activity into an integrated model lifecycle exercise. The checklist is an assessment contract, not evidence that any learner deployment has already passed it.

## 1. Problem and data
- [ ] Define the intended user, decision and out-of-scope uses.
- [ ] Record dataset source, licence, retrieval date, version and permitted use.
- [ ] Document target construction, class balance, exclusions and known limitations.
- [ ] Separate train, validation and test data before learning preprocessing parameters.
- [ ] Record leakage checks and a simple baseline.

## 2. Experiment and model
- [ ] Record code commit, environment, model architecture, hyperparameters and random seeds.
- [ ] Track training and validation metrics.
- [ ] Report appropriate test metrics and subgroup error analysis.
- [ ] Compare against a baseline and explain the practical significance of the result.
- [ ] Save the model artifact with an explicit version or immutable reference.
- [ ] Include a model card covering intended use, limitations, bias, data and licence.

## 3. Application and interface
- [ ] Validate input type, size and acceptable range.
- [ ] Define a stable request/response schema.
- [ ] Provide understandable error messages and safe failure behaviour.
- [ ] Include examples and clear limitations in the UI.
- [ ] Do not expose training data, secrets, internal paths or raw stack traces.

## 4. Tests and CI
- [ ] Unit-test preprocessing and prediction.
- [ ] Test valid, invalid, boundary and empty inputs.
- [ ] Include known-example regression tests.
- [ ] Test one batch request and model-load failure.
- [ ] Run lint, format and test checks on every pull request.
- [ ] Use deterministic, small fixtures in CI; do not download model weights during ordinary CI.

## 5. Operations and monitoring
- [ ] Record startup time, CPU memory use and per-request latency on the target free tier.
- [ ] Log operational metadata without logging sensitive user input.
- [ ] Define a basic service-health check.
- [ ] Describe input drift, data-quality degradation and model-performance monitoring.
- [ ] Define a rollback path to the previous known-good model.
- [ ] Document owner, issue-reporting route and retraining criteria.

## 6. Responsible deployment
- [ ] State who should not rely on the model.
- [ ] Explain uncertainty and failure cases to users.
- [ ] Provide a human review or escalation path where decisions can affect people.
- [ ] Review model and dataset licences and hosting terms.
- [ ] State retention, privacy and security boundaries.
- [ ] Do not present a public demo as a validated decision system.

## 7. Portfolio evidence
Submit a repository containing:
- [ ] README and architecture diagram with a text description.
- [ ] Reproducible training/evaluation instructions.
- [ ] Model card and data provenance record.
- [ ] Application source and tests.
- [ ] CI workflow and passing run link.
- [ ] CPU latency/resource report.
- [ ] Monitoring and rollback runbook.
- [ ] Limitations and a short reflection on what would be needed for production use.

## Suggested marking emphasis

| Area | Weight |
|---|---:|
| Problem framing, data governance and leakage prevention | 15% |
| Model quality and evaluation | 20% |
| Application and interface quality | 15% |
| Testing and CI | 15% |
| Operations, monitoring and rollback | 15% |
| Safety, privacy and responsible-use limitations | 10% |
| Reproducibility and communication | 10% |

A public URL is useful portfolio evidence, but it does not replace correctness, reproducibility, safety and operational evidence.
