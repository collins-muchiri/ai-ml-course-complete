# Module 06 - LLM Inference and Serving Engines

**Estimated time:** 10 hours | **Prerequisites:** Modules 01-05 and Unit 19 or equivalent  
**Deliverable:** LLM workload profile and inference-engine evaluation

## Why LLM serving is a different workload

A conventional classifier may perform one forward pass and return a short result. A decoder-only language model generates a sequence token by token. The prompt is processed first, then each new token depends on preceding context. Request lengths vary and concurrent users compete for accelerator memory and compute.

A single average latency number hides important behaviour. Record time to first token (TTFT), inter-token latency (ITL), output tokens per second, end-to-end latency, queue wait, concurrency, memory and error rate.

## Prefill and decode

**Prefill** processes prompt tokens and creates initial key/value state. Longer prompts can require substantial compute and memory movement.

**Decode** generates output tokens one step at a time. At each step, the system uses model weights and cached attention state. Decode often has a different bottleneck from prefill.

A service must balance both. A workload with long prompts and short answers can behave differently from one with short prompts and long answers.

## KV cache

The KV cache stores key and value tensors from prior tokens. Without it, the model would recompute those representations at every generation step. With it, past context can be reused, at the cost of memory.

KV memory estimate = 2 x layers x KV heads x head dimension x cached tokens x bytes per value x active sequences.

This is only an estimate. Grouped-query attention, sliding windows, tensor parallelism, cache block allocation, prefix sharing and runtime implementation change actual allocation.

## Serving optimisations

- **Continuous batching:** insert new requests into an active batch as earlier sequences finish, instead of waiting for a fixed batch to complete.
- **Paged attention:** manage KV-cache blocks efficiently and reduce fragmentation associated with large contiguous allocations.
- **Prefix caching:** reuse cache state for shared prefixes when the engine and request conditions support it.
- **Chunked prefill:** divide long prompt processing into chunks so prefill does not monopolise the service.
- **Speculative decoding:** use a draft mechanism to propose tokens and a target model to verify them. Speedup depends on acceptance rate and overhead.
- **FlashAttention and related kernels:** reduce memory traffic for attention by changing how intermediate computations are organised.
- **Parallelism:** data parallelism replicates model instances; tensor parallelism splits computation within layers; pipeline parallelism distributes layer groups. These approaches introduce communication and scheduling costs.

## Compare engines, not marketing claims

Common choices include vLLM, Hugging Face serving and other specialised stacks. SGLang and TensorRT-LLM may be relevant depending on the environment. Compare supported model architectures and weight formats; hardware; precision and quantisation; batching and cache management; streaming API; adapter support; observability; licence; maintenance; and operational fit.

The fastest engine in one published benchmark is not automatically fastest for a different prompt distribution or accelerator.

## Workload design

Use representative combinations of prompt length, output length, concurrency and request arrival pattern. Avoid the same short prompt for every test if production prompts vary. Report p50, p95 and p99 TTFT and ITL, total generated tokens per second, successful requests per second, peak memory and failure rate.

Keep generation settings and model version fixed. Separate batching effects from precision changes.

## Beginner explanation

Imagine several people asking a librarian questions. The librarian first reads each question and gathers context, then speaks the answer a word at a time. If the librarian serves one person until the entire answer is finished, the waiting room grows. Continuous batching allows new people to be served as others finish, while the KV cache prevents rereading all earlier context for every new word.

## Advanced extension

- Derive a KV-cache capacity envelope for the selected architecture and context length.
- Compare prefill-bound and decode-bound traffic patterns.
- Evaluate long-context effects on short-request latency.
- Study scheduling fairness and starvation risk in mixed workloads.
- Test prefix-cache hit rates and memory retention.
- Analyse speculative decoding acceptance rate and end-to-end speedup.
- Evaluate disaggregated prefill/decode only when model, network, cluster and workload justify added complexity.

## Practical lab

1. Choose a small model with a compatible licence and available runtime.
2. Build a workload matrix with three prompt-length buckets and two concurrency levels.
3. Measure TTFT, ITL, output tokens per second and memory where exposed.
4. Compare one configuration change such as batch limits, cache settings or precision.
5. Report quality and operational effects.
6. If GPU compute is unavailable, use public traces or a documented simulation. Do not present simulated numbers as measured hardware performance.

## Assessment

1. What is the difference between prefill and decode?
2. Why does the KV cache consume memory?
3. What does continuous batching change?
4. What problem does paged attention address?
5. Why must a benchmark describe prompt and output distributions?

**Submission:** workload matrix, engine decision table, benchmark report and compatibility notes.

## Further resources

- [vLLM documentation](https://docs.vllm.ai/en/latest/)
- [Hugging Face: Optimising inference](https://huggingface.co/docs/transformers/main/llm_optims)
- [Hugging Face: Continuous batching](https://huggingface.co/docs/transformers/en/continuous_batching)
- [Deep Dive: Optimizing LLM inference - Julien Simon](https://www.youtube.com/watch?v=hMs8VNRy5Ys)
- [LLM inference optimisation - KV cache, batching and parallelism](https://www.youtube.com/watch?v=6GtVSAO64mE)
