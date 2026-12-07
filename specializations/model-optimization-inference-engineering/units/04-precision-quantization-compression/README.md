# Module 04 - Precision, Quantisation and Model Compression

**Estimated time:** 10 hours | **Prerequisites:** Modules 01-03 and model evaluation  
**Deliverable:** Quality-performance comparison across at least two model variants

## Why compress a model

Model weights and intermediate tensors occupy memory and move through hardware. Reducing precision or parameter count can lower memory requirements, improve cache behaviour, reduce bandwidth use and enable faster arithmetic on hardware with efficient low-precision support.

Compression is not automatically a speed improvement. A smaller artefact may still use the same expensive operations, require conversion overhead or run on hardware without a fast kernel for its representation. The valid conclusion comes from measurement on the target path.

## Numeric representations

- **FP32:** 32-bit floating point; widely used as a numerical baseline.
- **FP16:** 16-bit floating point with a narrower exponent range than FP32.
- **BF16:** 16-bit floating point with an exponent range closer to FP32 and fewer mantissa bits than FP16.
- **FP8:** 8-bit floating-point formats supported by selected hardware and runtimes.
- **INT8:** 8-bit integer representation often used for weights and activations.
- **INT4:** 4-bit representation used in some weight-only LLM quantisation methods.

Format names do not guarantee compatibility. Support depends on architecture, kernels, model operations, runtime and library version.

## Quantisation intuition

Quantisation maps a range of floating-point values to fewer representable values. A common affine mapping is:

`x_float ≈ scale × (q_integer - zero_point)`

The **scale** controls the step size. The **zero point** represents real zero in the integer range. Symmetric quantisation typically uses zero point zero; asymmetric quantisation can represent an offset range.

Per-tensor quantisation uses one scale for a tensor. Per-channel quantisation uses separate scales for channels and can preserve accuracy better when channel ranges differ.

## PTQ and QAT

- **Post-training quantisation (PTQ):** quantise a trained model without retraining. Dynamic methods can determine activation ranges during execution. Static methods use calibration data to estimate ranges in advance.
- **Quantisation-aware training (QAT):** simulate quantisation effects during training so the model can adapt.

Calibration data should represent deployment distribution and cover important input ranges. A calibration set that excludes a rare but important group can create hidden failures.

## Other compression methods

- **Pruning:** remove weights or structures that contribute little to the objective. Structured pruning removes units, channels or heads and is more likely to map to ordinary dense kernels. Unstructured sparsity may not be faster unless hardware and runtime exploit it.
- **Knowledge distillation:** train a smaller student to approximate a larger teacher. Evaluate the student independently.
- **Low-rank factorisation:** approximate a large matrix using products of smaller matrices.
- **Weight sharing/codebooks:** represent repeated or grouped parameter values compactly.
- **Adapters and low-rank adaptation:** reduce trainable parameter footprint during adaptation. They do not necessarily reduce base-model inference cost unless merged or served efficiently.

For LLMs, AWQ, GPTQ and other weight-only approaches are specialised methods. Evaluate supported formats, hardware kernels and quality behaviour rather than treating the method name as a speed guarantee.

## Evaluate the quality cost

Use task-relevant measures: accuracy, macro-F1, precision/recall at the operating threshold, calibration, regression error, ranking quality, robustness and subgroup performance. For generative models, use a stable evaluation set, automated checks where valid, human review for quality-sensitive tasks and safety tests.

Report original and compressed artefact size; load time and peak memory; latency distribution and throughput; task metric changes; calibration/confidence behaviour; hardware, runtime, kernel and precision; failed inputs, outliers and subgroup results.

Define an acceptable quality tolerance before running the optimisation. Do not move the tolerance after observing the result.

## Beginner explanation

Imagine storing measurements to the nearest whole centimetre instead of to many decimal places. Storage becomes simpler, but small differences disappear. Quantisation does something similar to model numbers. Whether the loss matters depends on the task and how the hardware uses the new numbers.

## Advanced extension

- Derive quantisation error bounds under selected assumptions.
- Compare calibration strategies and outlier handling.
- Examine activation-aware weight quantisation, mixed precision and layer-wise precision allocation.
- Compare structured sparsity with unstructured sparsity on actual hardware.
- Explain why smaller models can fail to improve latency due to conversion, dequantisation, operator support or launch overhead.
- For high-stakes tasks, define subgroup and worst-case evaluation plans.

## Practical lab

1. Select a model and record FP32 or original precision as the baseline.
2. Create a lower-precision or quantised variant using a supported method.
3. Use a held-out calibration set when required.
4. Compare output differences and task metrics.
5. Benchmark both variants on the same machine and workload.
6. Check memory, latency and throughput including runtime costs.
7. Recommend deploy, reject or test on another target.

## Assessment

1. Explain scale and zero point in affine quantisation.
2. Contrast PTQ and QAT.
3. Why might unstructured pruning fail to improve latency?
4. Why should calibration data resemble deployment inputs?
5. What evidence is required before promoting a compressed model?

**Submission:** compression experiment card, quality comparison, benchmark output and deployment recommendation.

## Further resources

- [ONNX Runtime quantisation guide](https://onnxruntime.ai/docs/performance/model-optimizations/quantization.html)
- [Hugging Face model optimisation guides](https://huggingface.co/docs/transformers/main/llm_optims)
- [NVIDIA TensorRT documentation](https://docs.nvidia.com/deeplearning/tensorrt/)
