# Module 01 - Performance Engineering and Measurement

**Estimated time:** 7 hours | **Prerequisites:** Python basics and model evaluation  
**Deliverable:** Reproducible baseline benchmark and workload definition

## Why measurement comes first

Optimisation is a controlled engineering experiment. Changing a model before measuring it is like changing an engine because a vehicle feels slow without checking fuel, load, temperature or road conditions. Delay may come from network transfer, preprocessing, queueing, model loading, memory movement, serialisation or model computation.

A useful claim is measurable: "For model version X, payload distribution Y and concurrency Z on this machine, p95 end-to-end latency was 120 ms over this test window, with 0.2% errors and peak resident memory of 620 MB."

## Core terms

- **Latency:** elapsed time between a defined start and end event for one request.
- **Throughput:** successful requests completed per unit time.
- **Concurrency:** requests or operations in flight.
- **Utilisation:** fraction of available resource capacity being used.
- **Tail latency:** slow requests near the upper end of the latency distribution.
- **Service time:** processing time, excluding queue wait where the boundary allows that distinction.
- **TTFT:** time from an LLM request arriving until its first generated token is available.
- **Inter-token latency:** delay between subsequent generated tokens.
- **Memory footprint:** memory consumed by process, weights, activations, caches and runtime allocations.

Latency and throughput are not interchangeable. Batching can increase throughput while making an individual request wait longer. State which outcome matters and under what workload.

## Latency distributions

Do not report only an arithmetic mean. The p50 is the median. The p95 is the point below which 95% of measured requests completed. The p99 describes the slower tail. Percentile conventions vary between tools, so record the method.

A p50 of 40 ms and p99 of 900 ms indicates an unstable tail even if the mean looks acceptable. Queueing, garbage collection, data-dependent work, noisy neighbours, cold starts and resource contention can all affect the tail.

## Define the workload before benchmarking

Record model name/version/checksum; runtime and library versions; precision and execution provider; CPU/GPU details, memory and OS; input schema and payload distribution; request count, concurrency, arrival pattern and timeout; timing boundary; warm-up policy; background load; and task-quality baseline.

A benchmark without these details is difficult to reproduce.

## Minimum measurement protocol

1. Start from a clean process and record the environment.
2. Load the model once outside the timed request path, unless cold-start time is being studied.
3. Execute warm-up requests so one-time initialisation is not confused with steady-state work.
4. Run a low-concurrency baseline, then a controlled concurrency sweep.
5. Repeat trials and retain raw observations.
6. Report p50, p95, p99, throughput, error rate, memory and quality.
7. Keep payload distribution and output checks consistent across variants.
8. Include first-request results separately when cold-start matters.

The supplied [HTTP benchmark harness](../labs/benchmark_http.py) measures a JSON API. It is a teaching tool, not a production load-testing platform.

## Queueing intuition

Little's Law relates the average number of items in a stable system to arrival rate and average time in the system:

`L = λ × W`

Here L is average in-flight work, λ is average arrival rate and W is average time in the system. At 20 requests per second and 0.5 seconds average time, the average number in the system is about 10. This is not a guarantee about tail latency or a safe capacity target.

As offered load approaches sustainable capacity, queueing delay can rise sharply. A saturated system may show rising p95 and p99 before average throughput visibly drops.

Amdahl's Law gives an upper bound on speeding up part of a system. If fraction p of execution time is improved by factor s, total speedup is:

`Speedup = 1 / ((1 - p) + p/s)`

If only 20% of request time is accelerated by 2x, the whole request improves by about 11%, not 50%. Profile the end-to-end path.

## Beginner explanation

Think of a busy clinic reception. A clinician may complete a consultation quickly, but patients still wait because registration, triage or payment is slow. Measuring only consultation time gives a misleading picture. Model inference has the same problem: the model call is one stage in a longer workflow.

## Advanced extension

- Define open-loop and closed-loop load generation. Explain coordinated omission when a client waits for each response before sending the next request.
- Compare fixed concurrency with an arrival-rate test.
- Derive a capacity envelope with headroom, not only a peak-throughput point.
- Separate cold-start, warm steady-state and burst recovery.
- Explain why p99 requires enough observations and stable conditions.
- Include resource saturation, throttling, queue depth and failed-request analysis.

## Practical lab

1. Run a local JSON inference API or approved test endpoint.
2. Use the benchmark harness at two or more concurrency levels and repeat each run.
3. Save JSON output, environment details and payload description.
4. Compare p50, p95, p99, throughput and error rate.
5. Explain which request-path segment should be profiled next.

## Assessment

1. Why can throughput rise while individual latency also rises?
2. What does p99 reveal that p50 does not?
3. Why should model loading normally sit outside a steady-state request timer?
4. What can make a benchmark non-reproducible?
5. Why is a single maximum-throughput number not a capacity plan?

**Submission:** workload card, benchmark output, method and a one-page bottleneck hypothesis.

## Further resources

- [NVIDIA TensorRT performance measurement](https://docs.nvidia.com/deeplearning/tensorrt/10.x.x/performance/measurement-techniques.html)
- [Full Stack Deep Learning](https://fullstackdeeplearning.com/course/)
- [Deep Dive: Optimizing LLM inference](https://www.youtube.com/watch?v=hMs8VNRy5Ys)
