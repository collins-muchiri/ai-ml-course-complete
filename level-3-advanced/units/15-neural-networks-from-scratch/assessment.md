# Unit 15 , Assessment

## Knowledge quiz

1. Stacking two linear layers without a nonlinearity produces:
   - A) A quadratic model
   - B) A single linear model
   - C) A universal approximator
   - D) A convolutional model

2. The derivative of ReLU at an active input (x > 0) is:
   - A) 0
   - B) x
   - C) 1
   - D) Undefined everywhere

3. For softmax outputs, the gradient of cross-entropy w.r.t. the logits
   simplifies to:
   - A) (P - onehot(y)) / N
   - B) P^2 - y
   - C) log(P)
   - D) (P - P.mean()) / N

4. He initialization samples weights from a distribution scaled by:
   - A) 1 / fan_in
   - B) sqrt(2 / fan_in)
   - C) sqrt(6 / (fan_in + fan_out))
   - D) 2 / fan_out

5. A neuron is "dead" when:
   - A) Its weight norm exceeds 1
   - B) Its ReLU output is zero for every sample in the batch
   - C) Its gradient is larger than 1
   - D) Its bias equals zero

6. Backpropagation computes gradients by:
   - A) Re-training the model with perturbed weights
   - B) Applying the chain rule backwards through the computation graph
   - C) Solving the Hessian eigenproblem
   - D) Averaging the losses of random restarts

7. The loss first plateaus near log(2) on a 2-class problem, then drops. That
   plateau corresponds to:
   - A) Perfect classification already achieved
   - B) The model predicting a uniform distribution before finding signal
   - C) A diverging learning rate
   - D) Dead output neurons

8. Compared with MSE, cross-entropy is preferred with softmax outputs because:
   - A) It is cheaper to compute
   - B) It produces larger, healthier gradients and matches the probabilistic output
   - C) It avoids matrix multiplication
   - D) It requires no labels

9. The central-difference numerical gradient uses:
   - A) (L(w+eps) - L(w)) / eps
   - B) (L(w+eps) - L(w-eps)) / (2 * eps)
   - C) (L(w) - L(w-eps)) / eps
   - D) L(w+eps) / eps

10. An autograd framework (PyTorch, micrograd) primarily automates:
    - A) Data download
    - B) Learning-rate scheduling
    - C) Building the computation graph and applying the chain rule
    - D) GPU memory allocation

## Practical tasks

1. **Gradient check on your own net.** Modify the notebook's tiny network to
   `d_in=4, h=12, d_out=3` and a batch of 7 samples. Run the numerical
   gradient check and report the max absolute difference. It must be below
   1e-6; if not, find and fix the bug (introduce one on purpose first to see
   what a failing check looks like).

2. **Learning-rate experiment.** Train the spiral dataset with learning rates
   0.01, 0.1, and 2.0 for the same number of epochs. Record final accuracy
   and loss behavior for each, and write 3-5 sentences explaining the pattern
   (too slow / healthy / unstable).

3. **Capacity study.** Retrain the spirals with hidden sizes 2, 8, and 32.
   Explain in a short paragraph why hidden size 2 struggles while 32 succeeds,
   connecting the result to the expressivity of the first hidden layer's
   ReLU units.

## Answer key

1. B , composition of affine maps is affine, so depth adds nothing without nonlinearity.
2. C , ReLU passes active inputs through unchanged, so its slope there is 1.
3. A , softmax + cross-entropy collapses to (predicted probabilities minus one-hot target), averaged over the batch.
4. B , He initialization doubles the variance of a unit-variance init to compensate for ReLU zeroing half the inputs.
5. B , a ReLU unit with zero output for every input also has zero gradient forever.
6. B , backprop is the chain rule applied in reverse order of the forward graph, reusing intermediates.
7. B , with near-uniform predictions, loss per sample is -log(0.5) = log(2).
8. B , cross-entropy with softmax yields the simple, strong (P - t) gradient and aligns with probability outputs.
9. B , the central difference is symmetric and accurate to O(eps^2).
10. C , autograd records operations and differentiates through them automatically.

## Grading rubric

| Component | Points | What earns full credit |
|---|---|---|
| Knowledge quiz (10 x 4) | 40 | 8+ correct |
| Practical 1: gradient check | 15 | Max diff < 1e-6 with a brief explanation of the check |
| Practical 2: learning-rate experiment | 15 | Three rates tried, results recorded, correct diagnosis |
| Practical 3: capacity study | 15 | Three sizes tried, sound expressivity argument |
| Code quality | 15 | Seeded, commented, no copied code without understanding, asserts kept |
| **Total** | **100** | **Pass >= 70** |
