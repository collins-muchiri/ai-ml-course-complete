# Resource Catalog - Model Optimization, Inference & End-to-End Engineering

External resources support the repository's notes and labs. They are not required replacements for the open course material. Confirm version compatibility before copying commands into a project.

## Microsoft and Coursera

### Microsoft AI & ML Engineering Professional Certificate

[Microsoft AI & ML Engineering Professional Certificate - Coursera](https://www.coursera.org/professional-certificates/microsoft-ai-and-ml-engineering)

The programme is a five-course series:

1. Foundations of AI and Machine Learning
2. AI and Machine Learning Algorithms and Techniques
3. Building Intelligent Troubleshooting Agents
4. Microsoft Azure for AI and Machine Learning
5. Advanced AI and Machine Learning Techniques and Capstone

The programme describes intermediate Python prerequisites and an applied lifecycle project. Its coverage is broader than this specialisation.

| Coursera course | Use alongside this pathway |
|---|---|
| Foundations of AI and Machine Learning | Modules 02, 07 and 08 for infrastructure and deployment context |
| AI and Machine Learning Algorithms and Techniques | Modules 03 and 04 for algorithms and model optimisation context |
| Building Intelligent Troubleshooting Agents | Modules 06, 07 and 09 for LLM service and monitoring |
| Microsoft Azure for AI and Machine Learning | Module 08 |
| Advanced AI and Machine Learning Techniques and Capstone | Capstone planning and Module 09 architecture discussion |

Coursera access, graded assessments, certificate eligibility and promotional offers can change. Verify current price and access model before enrolling. Azure resources may incur charges independently of Coursera.

### Microsoft Learn

- [Inference endpoints in Azure Machine Learning](https://learn.microsoft.com/en-us/azure/machine-learning/concept-endpoints?view=azureml-api-2) - compare endpoint options and routing capabilities.
- [Online endpoints for real-time inference](https://learn.microsoft.com/en-us/azure/machine-learning/concept-endpoints-online?view=azureml-api-2) - understand deployment and traffic handling.
- [Safe rollout for online endpoints](https://learn.microsoft.com/en-us/azure/machine-learning/how-to-safely-rollout-online-endpoints?view=azureml-api-2) - practise blue-green deployment, direct testing, traffic mirroring and gradual promotion.

## Framework and runtime documentation

### PyTorch
- [Compiler tutorials](https://docs.pytorch.org/tutorials/compilers_index.html) - torch.compile, torch.export and compiler workflows.
- [Introduction to torch.compile](https://docs.pytorch.org/tutorials/intermediate/torch_compile_tutorial.html) - graph capture, compilation and graph breaks.
- [End-to-end torch.compile example](https://docs.pytorch.org/tutorials/intermediate/torch_compile_full_example.html) - compare eager and compiled execution.

### ONNX Runtime
- [Performance and model optimisation](https://onnxruntime.ai/docs/performance/) - performance topics and runtime guidance.
- [Quantisation](https://onnxruntime.ai/docs/performance/model-optimizations/quantization.html) - dynamic/static quantisation, calibration and debugging.
- [Execution providers](https://onnxruntime.ai/docs/execution-providers/) - device-specific execution and operator support.

### Hugging Face
- [Optimising inference](https://huggingface.co/docs/transformers/main/llm_optims) - KV cache, static cache and generation optimisation.
- [Continuous batching](https://huggingface.co/docs/transformers/en/continuous_batching) - batching and attention backend configuration.
- [Text Generation Inference](https://huggingface.co/docs/text-generation-inference/index) - text-generation serving deployment.

### vLLM
- [vLLM documentation](https://docs.vllm.ai/en/latest/) - serving, batching, cache management, quantisation, parallelism, speculative decoding and observability.
- [vLLM benchmarking](https://docs.vllm.ai/en/latest/benchmarking/) - workload benchmarking and performance evaluation.

### NVIDIA
- [TensorRT documentation](https://docs.nvidia.com/deeplearning/tensorrt/) - engine building, precision and deployment for supported NVIDIA hardware.
- [Performance measurement techniques](https://docs.nvidia.com/deeplearning/tensorrt/10.x.x/performance/measurement-techniques.html) - layer profiling and measurement.

## YouTube and video reinforcement

| Resource | Best used for | Link |
|---|---|---|
| Deep Dive: Optimizing LLM inference, Julien Simon | KV cache, continuous batching and speculative decoding | https://www.youtube.com/watch?v=hMs8VNRy5Ys |
| LLM inference optimisation | Prefill/decode, cache, batching and parallelism | https://www.youtube.com/watch?v=6GtVSAO64mE |
| Introduction to neural networks, 3Blue1Brown | Visual foundation for neural-network execution | https://www.youtube.com/watch?v=aircAruvnKk |
| Gradient descent, 3Blue1Brown | Beginner intuition for optimisation | https://www.youtube.com/watch?v=IHZwWFHWa-w |
| Backpropagation, 3Blue1Brown | How gradients move through a computation graph | https://www.youtube.com/watch?v=Ilg3gGewQ5U |
| PyTorch compiler tutorials | Official implementation walkthroughs | https://docs.pytorch.org/tutorials/compilers_index.html |

Video availability and titles can change. Official framework documentation remains the reference for API behaviour.

## Open courses and practice communities

- [Full Stack Deep Learning](https://fullstackdeeplearning.com/course/) - practical training on the complete ML product lifecycle.
- [MLOps Zoomcamp](https://github.com/DataTalksClub/mlops-zoomcamp) - open MLOps curriculum and project practice.
- [Hugging Face Learn](https://huggingface.co/learn) - model, transformer and deployment learning materials.
- [PyTorch tutorials](https://pytorch.org/tutorials/) - runnable framework and performance examples.

## How to use external material

1. Read the corresponding repository module first.
2. Watch or read one selected external resource to reinforce the concept.
3. Reproduce the example with versions pinned for your environment.
4. Record differences between the external tutorial and local environment.
5. Cite external material in your project report. Do not copy substantial copyrighted course notes into this repository.
