# Module 02 - Inference Fundamentals and Execution Paths

**Estimated time:** 8 hours | **Prerequisites:** Module 01 and a trained model  
**Deliverable:** Inference contract and execution-path trace

## What inference means

Training adjusts model parameters using data and an optimisation algorithm. Inference uses a fixed, trained model to produce an output for new input. It can happen in a notebook, scheduled batch job, mobile device, embedded device, streaming pipeline or hosted service.

A usable inference system validates inputs, applies compatible preprocessing, executes the model, interprets output and returns a stable response.

## The inference path

```text
Receive -> Authenticate -> Validate -> Preprocess -> Queue/Batch
        -> Load/Select Model -> Execute -> Postprocess -> Respond
        -> Emit Metrics and Logs
```

The order and ownership vary. Some platforms preprocess before the model server; others package preprocessing with the model. Define the contract and measure the whole path.

### Model loading and warm-up

Loading can include reading weights, allocating memory, initialising a runtime, selecting kernels, compiling graphs and warming caches. It may be expensive. A service that loads weights on every request is usually architected incorrectly for a long-running online endpoint. Serverless and scale-to-zero systems differ: cold starts are part of the service latency profile and must be measured.

### Preprocessing parity

If training used a particular feature order, normalisation, vocabulary, image resize, missing-value rule or tokenizer, inference must apply a compatible transformation. A mismatch can create silent quality loss. Bundle transformations with the model artefact or version them as part of the same release.

### Batch, online, streaming and asynchronous inference

- **Batch:** process a known collection, usually on a schedule. Optimise completion time, throughput, cost and recovery.
- **Online:** process a request and return a response within a latency objective.
- **Streaming:** process a continuous sequence of events or tokens; ordering and incremental state may matter.
- **Asynchronous:** accept work, return a job identifier and expose completion state later.

A platform can combine modes. Online inference might support urgent alerts while batch inference refreshes daily forecasts.

## Deterministic and stochastic behaviour

A classifier may return the same output for the same input when model and runtime configuration are fixed. Generative systems may be intentionally stochastic depending on sampling, temperature, random seeds and runtime behaviour. Tests must distinguish expected variation from regressions.

For predictive systems, test input schema, types, ranges and missing values; output schema and units; model and preprocessing versions; known and boundary examples; invalid input and timeout behaviour; and training-serving transformation consistency.

For LLM systems, also test prompt templates, tokenizer versions, stopping conditions, decoding settings, maximum context and output constraints.

## LLM prefill and decode

A decoder-only language model first processes the prompt. This is commonly called **prefill**. It then generates output autoregressively, one token after another. This is **decode**.

Prefill processes prompt tokens and is often compute-intensive. Decode repeatedly uses preceding context and is often constrained by memory traffic, scheduling, batch shape or token generation. The balance changes with prompt length, output length, architecture, precision and hardware.

The **KV cache** stores attention keys and values from previous tokens so the model does not recompute all prior attention projections for each new token. It speeds decoding but consumes memory.

A rough KV-cache estimate for a conventional transformer is:

`KV bytes ≈ 2 × layers × KV heads × head dimension × cached tokens × bytes per value × active sequences`

The factor 2 represents keys and values. Grouped-query attention, sliding windows, tensor parallelism, block allocation and allocator overhead change actual allocation.

## Beginner explanation

Training is like writing and rehearsing a recipe. Inference is preparing a new serving using the recipe. If ingredient order, measurements or oven settings differ, the result can change even when the recipe has not changed. Production inference must preserve assumptions made during training.

## Advanced extension

- Trace where state lives: request, worker, model process, cache, queue or external store.
- Explain concurrency interaction with mutable model state and tokenizers.
- Compare dynamic batching with client-side batching and identify queueing effects.
- Design idempotency and retry semantics for asynchronous jobs.
- Estimate KV-cache memory for a chosen architecture and explain assumptions.

## Practical lab

1. Choose a small model from the parent course or build a lightweight scikit-learn model.
2. Define a JSON input and output contract.
3. Create a prediction function that loads the model once and validates inputs.
4. Trace the complete request path and time each stage where possible.
5. Test valid, invalid, missing-field and boundary inputs.
6. Explain why model artefact and preprocessing must be versioned together.

## Assessment

1. Distinguish batch, online, streaming and asynchronous inference.
2. Explain cold-start versus warm request latency.
3. Explain training-serving skew.
4. Describe prefill, decode and the KV cache.
5. Identify essential model API contract fields.

**Submission:** inference contract, execution-path diagram, test cases and failure analysis.

## Further resources

- [Hugging Face: Optimising inference](https://huggingface.co/docs/transformers/main/llm_optims)
- [Hugging Face: Continuous batching](https://huggingface.co/docs/transformers/en/continuous_batching)
- [Microsoft AI & ML Engineering Professional Certificate](https://www.coursera.org/professional-certificates/microsoft-ai-and-ml-engineering)
