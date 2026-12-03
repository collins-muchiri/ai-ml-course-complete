# Unit 26 Project - Course Copilot

## Goal

Ship the mini-RAG as a real, reusable artifact: a clean Python module + CLI that answers questions
about this course from its own markdown files, backed by the retrieval eval harness, plus a written
analysis of three failure cases with the fixes you tried. No LLM API is required - the offline
extractive generator is a first-class citizen, with a documented hook where an API call would plug
in.

## Dataset

This course repository's own markdown: top-level README, `resources/*.md`, `progress/*.md`,
`level-*/units/*/README.md`, unit project specs, and capstone READMEs. The loader must find the
repo root robustly (cwd + parents + fallback) and degrade to a small fallback corpus outside the
repo.

## Requirements

- [ ] `copilot/` module with `load_corpus()`, `chunk_documents()`, `build_index()`, `retrieve(query, k)`, and `answer(query, k)` (extractive by default, documented LLM hook)
- [ ] CLI: `python -m copilot ask "your question" --k 3` prints the answer with `[n]` citations; `python -m copilot eval` runs the harness
- [ ] Eval harness retained: the 10-query set with expected sources, hit@1 and hit@3, skip logic for absent files
- [ ] TF-IDF path runs fully offline; FAISS / sentence-transformers path optional and guarded (Colab note)
- [ ] Failure-case analysis: 3 concrete failing queries (wrong file, wrong section, paraphrase miss), each with observed result, attempted fix, and before/after hit rate
- [ ] Safety note: prompt-injection instruction in the answer template and a statement of what must never enter the context (PII)
- [ ] Fixed seeds where randomness exists; README documents usage and design decisions
- [ ] Everything runnable offline on a fresh clone of the course repo

## Deliverables

- `copilot/` module + `__main__.py` CLI
- `eval/` - the eval set definition and harness output sample
- `failure_analysis.md` - the three failure cases with fixes
- `README.md` - usage, design decisions, cost/latency notes (top-k, chunk size), and the LLM hook

## Rubric

| Criterion | Points | Evidence |
|---|---|---|
| Module + CLI quality | 20 | Clean API, working `ask` and `eval` commands |
| Retrieval correctness | 15 | Robust root detection, heading chunking, cosine retrieval |
| Eval harness | 20 | 10 queries, hit@1/hit@3 reported, skip logic present |
| Failure analysis | 20 | 3 cases with observed results, attempted fixes, before/after numbers |
| Safety posture | 10 | Injection instruction + PII statement in the template |
| Reproducibility | 15 | Offline-first, guarded optional path, seeds fixed, clear README |
| **Total** | **100** | **Pass at 70** |
