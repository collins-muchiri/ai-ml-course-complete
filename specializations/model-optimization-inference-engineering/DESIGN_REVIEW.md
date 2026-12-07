# Course Design Review - Five Specialist Perspectives

This is a structured design simulation using five professional perspectives. It is not a claim that named external experts were recruited or that a real committee meeting took place. It makes design decisions and trade-offs explicit.

## 1. Machine-learning systems specialist

**Question:** Does the curriculum connect model behaviour to production constraints?

**Recommendation:** Treat validation quality, input contract, preprocessing, runtime representation and model version as one release unit. Evaluate compressed or exported models with task-level metrics, not file size alone.

**Design consequence:** Model cards, held-out evaluation, preprocessing parity and correctness checks are required in Modules 02-04 and the capstone.

## 2. Inference and performance specialist

**Question:** Does the course teach measurement before optimisation?

**Recommendation:** Start with workload characterisation and latency distributions. Distinguish cold start, service time, queueing, p95/p99, TTFT, inter-token latency and throughput. A single average or vendor benchmark is insufficient.

**Design consequence:** Module 01 establishes a reproducible baseline. Modules 05 and 06 require profiling and workload-specific measurements.

## 3. MLOps and platform specialist

**Question:** Can the learner move from a notebook into a release process?

**Recommendation:** Include model and environment provenance, API contracts, controlled deployment, smoke tests, telemetry and rollback. Keep cloud exercises optional so cost is not a barrier.

**Design consequence:** Modules 07 and 08 require a deployable service, release evidence, and local and Azure routes.

## 4. Instructional designer

**Question:** Can a beginner build a mental model while an experienced engineer still finds meaningful challenge?

**Recommendation:** Use a repeated lesson pattern: concrete situation, plain-language explanation, formal model, procedure, failure mode, advanced extension and evidence. Let experienced learners test out of familiar concepts only by demonstrating competence.

**Design consequence:** Every module has a beginner explanation, an advanced extension, practical work and assessment.

## 5. Production reliability and security specialist

**Question:** Does the curriculum avoid treating speed as the only success criterion?

**Recommendation:** Require SLOs, capacity headroom, safe traffic shifting, privacy-aware observability, overload behaviour, cost assumptions and rollback. Advanced serving architecture should be justified by workload, not fashion.

**Design consequence:** Modules 07-09 and the capstone include reliability, security, cost, incident response and architecture decision records.

## Points debated and resolved

| Debate | Resolution |
|---|---|
| Start with quantisation because it is visible and easy to demonstrate? | No. Establish a baseline and bottleneck diagnosis first. |
| Make GPU and Azure work mandatory? | No. The core pathway works on CPU and local tooling. |
| Teach only LLM serving because it is current? | No. Keep classic predictive inference and LLM serving as distinct workloads. |
| Require a universal speedup target? | No. Agree a task-specific objective before the experiment. |
| Put all content in Coursera or video links? | No. Repository notes and labs are self-sustaining; external material reinforces them. |
| Treat nine years of experience as a separate course? | No. Add advanced architecture, queueing, capacity and failure-analysis tasks to every stage. |

## Final design decision

Build a nine-module specialisation inside AI & ML Course Complete. Preserve the existing 27-unit core sequence, connect the new stage to the course portal, and assess learners through reproducible artefacts and a controlled end-to-end capstone.
