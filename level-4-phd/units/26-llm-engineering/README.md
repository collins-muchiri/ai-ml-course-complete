# Unit 26 - LLM Engineering

**Level 4 · Unit 26 · Est. 15 h · Prerequisites: Unit 25**

## Overview

Using an LLM is easy; engineering a reliable system around one is not. This unit covers the anatomy
of LLMs at the level engineers need, the prompting patterns that actually change behavior, and the
architecture that dominates applied work: retrieval-augmented generation (RAG). You will also learn
to evaluate LLM systems with rubrics and your own eval sets, to engineer for cost and latency, to
choose between prompting, fine-tuning, and RAG, and to defend against prompt injection and PII
leakage. The lab builds a working mini-RAG over this course repository's own markdown files -
chunking by heading, TF-IDF retrieval that runs offline everywhere, an assembled augmented prompt
with citations, and a 10-query eval set scoring retrieval hit rate - with guarded optional cells
upgrading the retriever to sentence-transformers + FAISS.

## Learning objectives

After this unit you can:

- Explain the transformer decoder stack, tokenization, and why context windows shape everything.
- Apply prompting patterns: zero-shot, few-shot, chain-of-thought, and structured output.
- Diagram the RAG pipeline: chunk -> embed -> retrieve -> augment -> generate.
- Choose chunking strategies (by heading vs fixed windows) and justify the trade-offs.
- Explain embeddings, approximate nearest neighbor search, and what FAISS accelerates.
- Build your own eval set with expected sources and score retrieval hit@k.
- Draft faithfulness / relevance / groundedness rubrics for generated answers.
- Reason about cost and latency (top-k, chunk size, model size, caching).
- Decide between prompting, RAG, and fine-tuning with a decision table.
- Name the main safety risks: prompt injection, PII exposure, and abuse.

## Theory

- **LLM anatomy recap.** A decoder-only transformer (attention + MLP blocks, residual stream,
  layer norm) maps a token sequence to next-token probabilities. Text enters as subword tokens, so
  budget, latency, and cost all scale in tokens, not words. The context window is the working
  memory; everything the model "knows" about your task must fit inside it or be retrieved into it.
- **Zero-shot prompting.** State the task, the role, the constraints, and the output format. The
  biggest wins come from specificity: vague prompts produce vague outputs.
- **Few-shot prompting.** Include 2-5 worked input-output examples inside the prompt (in-context
  learning, demonstrated at scale by GPT-3). Examples teach format and edge-case handling better
  than instructions alone.
- **Chain-of-thought.** Ask the model to reason step-by-step before answering; it trades output
  tokens for accuracy on multi-step problems. Combine with structured output (JSON with a fixed
  schema) so downstream code can consume results deterministically.
- **RAG architecture.** Chunk documents -> embed chunks -> index -> retrieve top-k for a query ->
  assemble an augmented prompt with the evidence -> generate with instructions to cite and to
  abstain when evidence is missing. RAG grounds answers in your data and makes updates a re-index,
  not a retrain.
- **Chunking.** By heading (semantic units, coherent retrieved passages) vs fixed-size windows
  (predictable budgets, but can cut arguments in half). Heading chunking is the lab default.
- **Vector search.** Embeddings map text to vectors where closeness means semantic similarity.
  Exact search is O(N); FAISS indexes approximate nearest neighbors in sublinear time - the
  standard open-source tool (https://github.com/facebookresearch/faiss).
- **Evaluating LLM systems.** Build your own eval set: queries with expected sources (retrieval
  hit@k) and expected answer elements. Score generated answers with rubrics: faithfulness (does it
  only claim what the evidence supports), groundedness (are citations real), relevance (does it
  answer the question asked).
- **Cost/latency engineering.** Levers: top-k and chunk size (fewer, better chunks), smaller models
  for easy queries, caching frequent answers, streaming responses, and measuring cost per query.
  The retrieval step is usually the cheapest place to improve quality.
- **Prompt vs RAG vs fine-tune.** Prompting: cheapest, weakest control. RAG: fresh private knowledge
  with citations. Fine-tuning (see LoRA, https://arxiv.org/abs/2106.09685): persistent behavior or
  format, at retraining cost. Default order: try prompting, then RAG, then fine-tune.
- **Agents concept.** An LLM in a loop with tools: the model decides which function to call
  (search, calculator, API), observes results, and iterates. Powerful, and it inherits every safety
  risk multiplied by actions.
- **Safety.** Prompt injection: untrusted text in retrieved documents or user input can hijack
  instructions - treat retrieved content as data, never as commands. PII: redact or gate what enters
  the context. Abuse: rate-limit, log, and constrain outputs to your product's intent.

## Lab walkthrough

Open `notebook.ipynb` and run it top to bottom (scikit-learn only, fully offline):

1. **Root detection (cell 2).** `Path.cwd()` + parents + fallback paths locate the repo root from
   a notebook or script; it degrades to a built-in fallback corpus if run outside the repo.
2. **Corpus + chunking (cells 3–4).** Globs collect the top-level README, resources, progress
   tracker, unit READMEs, project specs, and capstone READMEs; documents split at `##` headings
   into chunks (the text before the first heading is kept too).
3. **TF-IDF retrieval (cells 5–6).** `TfidfVectorizer` (L2-normalized, so dot product = cosine) and
   a `retrieve(query, k)` function; two demo queries print scored top chunks with source + heading.
4. **Eval set (cells 7–8).** Ten queries, each with the file it should retrieve; hit@1 and hit@3
   printed with skip logic for expected files absent from the current checkout.
5. **Augmentation (cells 9–10).** `build_rag_prompt` assembles a grounded, citation-forcing prompt;
   an extractive placeholder stands in for the LLM call offline.
6. **Semantic upgrade (cells 11–12).** Optional and guarded: sentence-transformers + FAISS if both
   are installed (model download, Colab-friendly), FAISS over SVD-projected TF-IDF if only FAISS is
   present, otherwise printed pip/Colab instructions.

Typical outcome: hit@1/hit@3 near-perfect on queries whose target files exist in the checkout, and
the demo prompt shows clean `[1]`/`[2]` citations pointing at real source files.

## Tools

- scikit-learn (TF-IDF, cosine, TruncatedSVD) - the offline baseline, always available.
- faiss-cpu (https://github.com/facebookresearch/faiss) and sentence-transformers
  (https://www.sbert.net/) - optional guarded semantic layer.
- Papers: GPT-3 https://arxiv.org/abs/2005.14165 , InstructGPT https://arxiv.org/abs/2203.02155 ,
  LoRA https://arxiv.org/abs/2106.09685 , Scaling Laws https://arxiv.org/abs/2001.08361

## Video lessons

| Lesson | Channel | Link / how to find |
|---|---|---|
| Deep dive into LLMs like ChatGPT - how the models work and how to build with them | Andrej Karpathy | https://www.youtube.com/watch?v=7xTGNNLPyMI |
| Let's build GPT-2 (124M) - the transformer decoder internals from scratch | Andrej Karpathy | https://www.youtube.com/watch?v=l8pRSuU81PU |
| MLOps Zoomcamp - production practices that apply to LLM systems too | DataTalks.Club | https://github.com/DataTalksClub/mlops-zoomcamp |

## Exercises

1. **Chunking A/B test** - Add a fixed-window chunker (e.g., 400 characters with 50-character overlap) as an alternative to the lab's `##`-heading chunking, rebuild the TF-IDF index over the same corpus, and rerun the unchanged 10-query eval set. Report hit@1 and hit@3 for both chunkers side by side and state, in two sentences, which you would ship and why.
2. **Harder queries** - Extend the eval set with 5 adversarial queries: paraphrases of existing heading titles, synonyms the corpus never uses, and one multi-file question. Diagnose the worst failure by printing the scored top-5 chunks, then test exactly one fix (raise k, add query expansion, or add the SVD-based semantic layer from the guarded cells) and report the new hit@1.
3. **Score the answer layer** - Draft a three-criterion rubric (faithfulness, groundedness, relevance) with concrete 0/1/2 anchors, then score the lab's extractive placeholder answers on 3 of your eval queries. Identify one query where retrieval succeeded but the assembled prompt could still yield an unfaithful or uncited answer, and quote the prompt line you would change.

Revisit [assessment.md](assessment.md) after attempting each exercise - its answer key shows the reasoning pattern expected.

## Project

Complete `project/README.md` - **Course copilot**. Ship the mini-RAG as a clean module + CLI, keep
the eval harness, and write an analysis of three failure cases with fixes you actually tried.

## Assessment

`assessment.md` holds a 10-question knowledge quiz (anatomy, prompting, RAG, vector search, eval,
cost, decision table, safety), three practical tasks, the answer key, and the grading rubric
(quiz 40, practicals 45, code quality 15; pass at 70).

## Files in this unit

- [README.md](README.md) - this file
- [notebook.ipynb](notebook.ipynb) - mini-RAG lab over the course repo's own markdown
- [assessment.md](assessment.md) - quiz, practicals, answer key, rubric
- [project/README.md](project/README.md) - Course copilot project spec

## Further reading

- Language Models are Few-Shot Learners (GPT-3) - in-context learning at scale:
  https://arxiv.org/abs/2005.14165
- InstructGPT - training models to follow instructions: https://arxiv.org/abs/2203.02155
- LoRA - Low-Rank Adaptation of Large Language Models: https://arxiv.org/abs/2106.09685
- Scaling Laws for Neural Language Models: https://arxiv.org/abs/2001.08361
- FAISS documentation: https://github.com/facebookresearch/faiss
- sentence-transformers documentation: https://www.sbert.net/
- Stanford CS224n course page (NLP with deep learning): https://web.stanford.edu/class/cs224n/


## Optional full-generation extension

The required notebook remains fully offline and uses an extractive placeholder after retrieval. Learners who have a local or hosted model may complete the [Optional Generation Extension](GENERATION_EXTENSION.md), which defines a provider-neutral adapter, answer-level evaluation, citation validation, abstention and prompt-injection tests. This extension is optional and must not require paid access or API credentials for the core unit assessment.
