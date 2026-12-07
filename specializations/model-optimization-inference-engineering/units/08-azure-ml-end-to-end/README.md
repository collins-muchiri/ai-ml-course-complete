# Module 08 - Azure ML and End-to-End Deployment

**Estimated time:** 10 hours | **Prerequisites:** Modules 01-07, basic cloud and Git knowledge  
**Deliverable:** Deployment package, controlled rollout plan and rollback evidence

## The end-to-end lifecycle

A production workflow connects source code, data references, experiment records, model artefacts, evaluation results, environment dependencies, model registration, deployment configuration, identity, monitoring and release approval.

```text
Source + Data -> Validate -> Train -> Evaluate -> Register
              -> Package -> Deploy -> Test -> Route Traffic
              -> Monitor -> Review -> Roll Back or Improve
```

Every transition should leave enough evidence to reconstruct what was deployed and why.

## Azure Machine Learning concepts

Azure Machine Learning provides managed services for developing and operating ML workflows. Focus on workspace and resource organisation; environment and dependency definition; job and pipeline execution; model artefact registration; managed online endpoints; batch endpoints; identity and network configuration; and logs and endpoint metrics.

An endpoint provides an invocation interface. A deployment behind it contains the model-serving implementation and compute configuration. Multiple deployments can support safe traffic transitions.

## Managed online and batch inference

**Online endpoints** are appropriate when a caller needs a response within a defined request-time objective. They require capacity planning, concurrency limits, authentication and monitoring.

**Batch endpoints** suit collections scored as jobs and returned later. Evaluate job startup, data movement, parallelism, retry behaviour and completion time.

The choice is a workload decision. A nightly forecast processing a million rows does not necessarily belong behind a low-latency online endpoint.

## Safe rollout

1. Keep the existing deployment serving production traffic.
2. Create a second deployment with the new model and environment.
3. Invoke the new deployment directly with known test inputs.
4. Compare schema, correctness, latency, errors and resource use.
5. Mirror permitted traffic if platform and data policy support it.
6. Send a small share of live traffic to the new deployment.
7. Increase traffic only when predeclared checks pass.
8. Retain the previous deployment until the rollback window closes.
9. Remove old resources only after approval.

Mirrored requests consume compute and may contain sensitive information. Use only when governance permits it. Mirrored output should not silently change the response delivered to callers.

## Deployment evidence

A release record should include source commit/build identifier; model version and checksum; environment and dependency versions; training data lineage or approved reference; evaluation report and approval; endpoint and deployment configuration; identity and network design; smoke test results; deployment time and traffic allocation; monitor thresholds, alert destination and rollback owner.

## Cost and security controls

Cloud resources can incur charges. Before provisioning, confirm regional price, quota and supported compute; set budget alerts where available; use the smallest suitable compute; avoid leaving endpoints, clusters, disks or public IP resources running; follow teardown instructions; do not put secrets in GitHub or notebook outputs; apply least privilege; and keep sensitive datasets in controlled storage.

The repository core can be completed locally. A learner should never be required to spend money to pass.

## Beginner explanation

The model file is like a packaged application. Deployment is not just copying it to a server. The environment, dependencies, access rules, health checks, traffic routing, monitoring and previous version all matter. Azure ML is one managed way to coordinate these elements.

## Advanced extension

- Compare managed online endpoints with Kubernetes-hosted serving in terms of control, operational burden, scaling and cost.
- Design promotion gates across development, staging and production.
- Define rollback triggers using model quality and service health.
- Describe reproducibility across subscription, workspace, region and resource boundaries.
- Map the lifecycle to the repository's GitHub Actions and MLflow workflows.
- Include data residency, private networking, key management and service-to-service identity in an architecture review.

## Practical lab

**Local route:** package the Module 07 API; build a container or reproducible environment; run tests and benchmark; simulate blue-green routing with two local versions; promote only after checks; demonstrate rollback and record release metadata.

**Optional Azure route:** follow current Microsoft Learn setup; register model and environment; create a managed online endpoint and deployment; invoke a known request; add a second deployment; practise safe rollout; inspect logs and metrics; then delete or stop all resources created for the lab and verify teardown.

## Assessment

1. When should batch inference be preferred to an online endpoint?
2. What is the role of model registration?
3. Explain how blue-green release protects users.
4. What is the risk of traffic mirroring?
5. Which cost and identity controls should be checked before creating resources?

**Submission:** deployment architecture, environment manifest, release record, smoke test, rollout evidence and teardown checklist.

## Microsoft and Coursera integration

The Microsoft AI & ML Engineering Professional Certificate is a companion route. Its five courses cover AI/ML foundations and infrastructure, algorithms, intelligent troubleshooting agents, Azure workflows and advanced techniques with a capstone. Use it to deepen lifecycle context, but use this module's labs and rubric for the specific inference-engineering outcomes.

Access, certificate eligibility and Azure costs vary by offer and subscription. Check current Coursera terms and Azure pricing before enrolling or deploying.

## Further resources

- [Microsoft AI & ML Engineering Professional Certificate on Coursera](https://www.coursera.org/professional-certificates/microsoft-ai-and-ml-engineering)
- [Microsoft Learn: inference endpoints](https://learn.microsoft.com/en-us/azure/machine-learning/concept-endpoints?view=azureml-api-2)
- [Microsoft Learn: online endpoints for real-time inference](https://learn.microsoft.com/en-us/azure/machine-learning/concept-endpoints-online?view=azureml-api-2)
- [Microsoft Learn: safe rollout for online endpoints](https://learn.microsoft.com/en-us/azure/machine-learning/how-to-safely-rollout-online-endpoints?view=azureml-api-2)
