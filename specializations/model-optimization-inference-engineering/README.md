# Model Optimization, Inference & End-to-End Engineering

**Specialist pathway | 9 modules | approximately 80 guided hours, plus capstone work**

This pathway extends the four-level AI and ML curriculum. It focuses on the engineering work between a trained model and a dependable production inference system. It complements Units 15-22 rather than duplicating neural-network, transformer, fine-tuning, MLOps and monitoring foundations.

## Engineering outcomes

Learners will establish a defensible baseline for model quality, latency, throughput, memory and cost; distinguish training, offline inference, online inference and generative decoding; inspect computation graphs and execution providers; evaluate precision reduction, quantisation, pruning, distillation and compilation; match workloads to hardware and inference engines; build a reliable serving API; deploy through a controlled lifecycle; and justify trade-offs between accuracy, latency, throughput, reliability, privacy, energy and operating cost.

## Audience and pathways

| Path | Entry point | Evidence |
|---|---|---|
| Foundation bridge | New to deployment or performance engineering | Readiness check and baseline lab |
| Applied engineer | Python and model evaluation experience | All modules and capstone |
| Senior practitioner | Production ML, platform or systems experience | Diagnostics, architecture and failure analysis |
| 9+ year expert | Staff/principal or specialist | Workload model, benchmark method, capacity plan, ADR and technical review |

Experience does not replace evidence. Learners may test out of familiar topics by submitting the module diagnostic artefact.

## Prerequisites and access

Recommended: Python, NumPy/pandas, model evaluation, serialisation, Git, and basic neural-network/transformer understanding before Module 06. A GPU is not required for the core pathway. GPU and Azure exercises are optional. Cloud resources may incur charges; the open-source core can be completed locally.

## Learning design

Every module follows this sequence: concrete engineering situation; plain-language explanation; formal concepts and equations; procedure and tooling; failure modes; advanced extension; practical evidence. Repository notes, labs and rubrics are the authoritative path. Videos and external courses reinforce them but are not required.

## Curriculum map

| Module | Title | Hours | Main artefact |
|---|---|---:|---|
| 01 | Performance Engineering and Measurement | 7 | Reproducible baseline benchmark |
| 02 | Inference Fundamentals and Execution Paths | 8 | Inference contract and serving trace |
| 03 | Computation Graphs, Compilers and Runtime Optimisation | 9 | Export/runtime comparison |
| 04 | Precision, Quantisation and Model Compression | 10 | Quality-performance study |
| 05 | Hardware-Aware Inference and Kernel Profiling | 8 | Hardware bottleneck report |
| 06 | LLM Inference and Serving Engines | 10 | LLM workload and engine evaluation |
| 07 | Production Serving Systems and API Engineering | 10 | Tested inference service |
| 08 | Azure ML and End-to-End Deployment | 10 | Controlled deployment and rollback |
| 09 | Production Operations, Capacity and Advanced Systems Design | 8 | Architecture decision record and runbook |

Hours are planning estimates. Capstone work is estimated separately at 20-35 hours.

## Module objectives

1. **Performance engineering:** define workload and service objective; measure p50/p95/p99, throughput, error rate and memory; separate cold-start, queueing and execution time.
2. **Inference fundamentals:** trace loading, preprocessing, execution and postprocessing; compare batch, online, streaming and asynchronous inference; explain prefill, decode and KV cache.
3. **Graphs and compilers:** understand fusion, constant folding, dead-code elimination, graph partitioning, torch.compile, torch.export and ONNX Runtime.
4. **Precision and compression:** evaluate FP16/BF16/FP8/INT8/INT4, PTQ, QAT, calibration, pruning, distillation and low-rank methods without losing task quality.
5. **Hardware-aware inference:** reason about CPU caches, SIMD, GPU memory, kernel launches, memory bandwidth and execution providers.
6. **LLM serving:** measure TTFT, inter-token latency and tokens/second; understand continuous batching, paged attention, prefix caching, chunked prefill and speculative decoding.
7. **Production API engineering:** design contracts, validation, bounded concurrency, queueing, backpressure, observability, authentication and safe rollout.
8. **Azure ML lifecycle:** package, register, deploy, test, monitor and roll back models using managed endpoints; provide a local route for learners without cloud access.
9. **Operations and advanced design:** define SLOs, error budgets, capacity headroom, cost per success, incident response and distributed serving trade-offs.

## Assessment

| Component | Weight |
|---|---:|
| Concept checks and teach-back | 10% |
| Practical labs | 20% |
| Benchmark and optimisation study | 20% |
| Serving and deployment | 20% |
| Capstone and technical defence | 30% |

Pass requires 70% overall and all mandatory capstone gates: correctness, declared quality tolerance, reproducibility, security and rollback.

## Capstone

Choose a compact predictive service (for example, synthetic stockout-risk scoring, fault triage or demand forecasting) or an LLM inference service using a model with an appropriate licence. Produce a model card, workload brief, baseline, controlled optimisation experiments, tested API, benchmark report, deployment record, SLO, cost assumptions, runbook and architecture decision record. Use [CAPSTONE.md](CAPSTONE.md).

## Runnable reference application

Build and run the accompanying [inference-serving reference application](reference-application/README.md). It includes model benchmarking, a reproducible INT8 quantisation experiment, FastAPI single and batch endpoints, Docker packaging, automated tests, GHCR image publication and an optional controlled deployment workflow.

## Course files

- [Five-perspective design review](DESIGN_REVIEW.md)
- [Assessment rubric](ASSESSMENT_RUBRIC.md)
- [External resource catalog](RESOURCE_CATALOG.md)
- [Specialist progress tracker](PROGRESS_TRACKER.md)
- [Experiment log template](EXPERIMENT_LOG_TEMPLATE.md)
- [Architecture decision record template](ARCHITECTURE_DECISION_RECORD_TEMPLATE.md)
- [Practical labs](labs/README.md)

## Links to existing course foundations

Use Units 16, 19, 20, 21 and 22 in the parent course as preparation. The Microsoft AI & ML Engineering Professional Certificate on Coursera is an optional companion. Access, certificate eligibility and Azure usage costs can vary; check current terms before enrolling or provisioning services.
