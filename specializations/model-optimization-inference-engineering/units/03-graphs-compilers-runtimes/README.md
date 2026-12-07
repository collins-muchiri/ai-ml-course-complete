# Module 03 - Computation Graphs, Compilers and Runtime Optimisation

**Estimated time:** 9 hours | **Prerequisites:** Module 02, basic PyTorch recommended  
**Deliverable:** Measured comparison of eager, compiled or exported execution

## The model as a computation graph

A model forward pass can be represented as operations connected by tensors:

```text
Input -> Linear -> ReLU -> Linear -> Softmax -> Output
```

The graph describes dependencies. A runtime decides how to schedule operations, move tensors, select kernels and use hardware. The same mathematical model can run through different execution paths with different speed, memory use and numerical behaviour.

## Graph-level optimisation

- **Constant folding:** calculate operations that depend only on fixed values ahead of time.
- **Dead-code elimination:** remove computations whose outputs are unused.
- **Operator fusion:** combine operations to reduce intermediate memory writes and kernel launches.
- **Layout transformation:** choose tensor layouts suited to target kernels.
- **Common subexpression elimination:** reuse repeated computations where valid.
- **Graph partitioning:** split the graph into supported segments for different execution providers or devices.

Transformations must preserve required output behaviour within application-specific numerical tolerance.

## Compilation

A compiler captures a graph or program, transforms it and prepares an execution plan for a target backend. Compilation can add start-up cost, memory use and compatibility constraints while improving steady-state speed.

PyTorch provides torch.compile for graph capture and compilation. It may encounter graph breaks when code cannot be captured. A graph break is not necessarily a correctness failure, but it may reduce optimisation opportunity. Measure the real workload and include compilation and warm-up time if users experience it.

Do not build new material around TorchScript as the default compilation path. PyTorch documentation states TorchScript is no longer in active development; study torch.compile and torch.export for current workflows.

## Export and ONNX Runtime

ONNX is an open model representation for interoperability. A common workflow is:

```text
PyTorch model -> Exported ONNX graph -> Validation
              -> Graph optimisation -> Execution provider
```

ONNX Runtime applies graph optimisation and runs supported graphs through different execution providers. Provider availability, supported operators, device versions and drivers matter. A graph that appears to target a GPU may still contain CPU execution or transfers if operations are unsupported. Verify actual placement and logs.

## Numerical and compatibility checks

Fix the test input set and preprocessing; compare output shapes and types; calculate maximum and mean absolute error; test boundary and variable input sizes; test dynamic shapes and batch sizes; measure warm-up, steady-state and memory separately; record fallback operations, graph breaks and provider selection.

Floating-point operations are not always associative. Reordering or changing precision can produce small numerical differences. Choose tolerances based on the task and a representative validation set.

## Beginner explanation

A computation graph is a route map for calculations. A compiler looks for parts of the route that can be combined, removed or carried out more efficiently. The map can change, but the destination and expected result must stay correct.

## Advanced extension

- Compare static and dynamic shapes, compilation caches and guard failures.
- Explain graph breaks and recompilation risk under shape polymorphism.
- Evaluate graph partitioning when an accelerator supports only part of the model.
- Study memory planning, tensor lifetime and operator fusion.
- Consider compilation latency, binary size, kernel cache and deployment compatibility.
- Design a portability matrix across CPU and accelerator targets.

## Practical lab

1. Start with a small PyTorch model and a fixed evaluation input set.
2. Run eager inference and capture wall-clock and memory observations.
3. Try torch.compile where supported. Exclude initial compilation cost from steady-state timing but report it separately.
4. Export to ONNX where supported by model and installed versions.
5. Run ONNX Runtime and compare outputs and timings.
6. Identify unsupported operators, graph breaks, provider fallbacks or shape limitations.
7. Submit evidence for quality, latency, memory, warm-up and compatibility.

Use a small model so the lab is feasible on CPU. GPU acceleration is optional.

## Assessment

1. What problem does operator fusion attempt to reduce?
2. Why can graph partitioning introduce data-transfer overhead?
3. Why report compilation time and steady-state time separately?
4. What does a graph break imply for torch.compile?
5. Why is ONNX export not proof that the model executes entirely on a GPU?

**Submission:** export/runtime comparison, output validation and operator compatibility note.

## Further resources

- [PyTorch compiler tutorials](https://docs.pytorch.org/tutorials/compilers_index.html)
- [Introduction to torch.compile](https://docs.pytorch.org/tutorials/intermediate/torch_compile_tutorial.html)
- [End-to-end torch.compile tutorial](https://docs.pytorch.org/tutorials/intermediate/torch_compile_full_example.html)
- [ONNX Runtime quantisation and graph optimisation](https://onnxruntime.ai/docs/performance/model-optimizations/quantization.html)
