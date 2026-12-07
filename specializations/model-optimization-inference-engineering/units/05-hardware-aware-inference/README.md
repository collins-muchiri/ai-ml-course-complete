# Module 05 - Hardware-Aware Inference and Kernel Profiling

**Estimated time:** 8 hours | **Prerequisites:** Modules 01-04  
**Deliverable:** Bottleneck report tied to a hardware and runtime target

## Software choices meet physical limits

A model runs on physical devices. CPU cores, caches, memory channels, GPUs, accelerator memory, interconnects and kernel implementations constrain performance. A mathematically efficient model can be slow if it does not match target hardware.

## CPU execution

CPUs can be effective for smaller models, low concurrency, diverse control flow and deployments where power, cost or availability favour CPU-only systems. Important characteristics include core count and clock behaviour; SIMD/vector support; cache hierarchy and cache misses; memory bandwidth and NUMA placement; thread pools and context switching; and operator support.

A model can slow down when multiple libraries each create their own thread pools. Benchmark realistic thread settings and record environment variables.

## GPU execution

GPUs provide high parallel compute throughput, but moving data and launching kernels also costs time. A tiny model with small batches may not use the GPU efficiently. A large transformer can be constrained by memory bandwidth or KV-cache capacity rather than arithmetic throughput.

Measure host-to-device and device-to-host transfers where applicable. Keep tensors on the accelerator when the workflow permits. Check that runtime uses the intended device and unsupported operators are not causing fallback.

## Compute-bound and memory-bound workloads

A rough diagnostic is **arithmetic intensity**, the number of arithmetic operations performed per byte moved. Low intensity can indicate that memory bandwidth limits performance. High intensity can make compute throughput more important. A roofline model compares achievable performance to memory bandwidth and compute ceilings.

This is a model, not a substitute for profiling. Real systems also have launch overhead, synchronisation, cache effects, contention and imperfect kernels.

## Kernel-level reasoning

An operator may be expensive because it launches a kernel, reads a large tensor, writes an intermediate tensor or forces a layout conversion. Fusing operations can reduce intermediate movement. A specialised kernel can exploit target architecture but reduce portability.

Record profiler version, collection mode, overhead and limitations.

## Runtime and hardware matching

| Runtime or tool | Typical role | Questions to test |
|---|---|---|
| PyTorch eager | Reference execution | Is the model correct and stable? |
| torch.compile | Graph capture and compilation | Are there graph breaks or recompilations? |
| ONNX Runtime | Portable graph execution | Which execution provider runs each node? |
| TensorRT | NVIDIA GPU inference optimisation | Are engine build, precision and hardware constraints acceptable? |
| OpenVINO | Intel CPU/GPU/NPU inference toolkit | Does the model map efficiently to the selected device? |

Do not choose a runtime from a benchmark on a different model, batch, sequence length, device or software version.

## Beginner explanation

A model's calculations are like work performed in a kitchen. A fast oven does not help if ingredients spend most of the time being carried between rooms. Hardware-aware optimisation asks where the work happens, where data moves and what resource is waiting.

## Advanced extension

- Build a simple roofline estimate and compare it with measured throughput.
- Analyse NUMA effects, CPU affinity, thread-pool oversubscription and memory locality.
- Compare launch-bound and memory-bound kernels.
- Study tensor layout, fusion, register pressure and occupancy where profiler information supports it.
- Explain the trade-off of a hardware-specific engine: speed may mean longer build time, extra artefacts, tighter compatibility and reduced portability.
- Model cross-device transfer and synchronisation cost in multi-accelerator deployment.

## Practical lab

1. Select one model and workload.
2. Establish a CPU baseline. Use GPU only if available.
3. Test two runtime or thread configurations.
4. Profile the slowest stage and identify evidence of the limiting resource.
5. Check device placement and memory.
6. Submit a hardware/runtime recommendation with compatibility caveats.

## Assessment

1. Define arithmetic intensity.
2. Give an example of a launch-bound workload.
3. Why does GPU availability not guarantee GPU speedup?
4. What can CPU thread oversubscription cause?
5. What trade-offs come with a hardware-specific engine?

**Submission:** profiler evidence, hardware inventory, bottleneck hypothesis and selected runtime decision.

## Further resources

- [NVIDIA TensorRT performance measurement](https://docs.nvidia.com/deeplearning/tensorrt/10.x.x/performance/measurement-techniques.html)
- [ONNX Runtime execution providers](https://onnxruntime.ai/docs/execution-providers/)
- [PyTorch compiler documentation](https://docs.pytorch.org/tutorials/compilers_index.html)
