# Mathematics readiness and bridge route

This guide helps learners identify skills to review before moving into intermediate and advanced machine learning. It is a readiness check, not an admissions test. Use paper or a basic calculator; no machine-learning library is required.

## Readiness checklist

Try each prompt without looking up a formula first. Mark **ready**, **review**, or **not yet** and write one sentence explaining your choice.

| Skill | Readiness prompt | Review route |
|---|---|---|
| Algebra | Solve `3x + 2 = 14` and rearrange `y = ax + b` for `x` when `a` is nonzero | Use an algebra refresher before Unit 05; the course does not contain a full algebra unit |
| Functions | Explain the input and output of `f(x) = x^2` and sketch its shape | Use a graphing refresher before Unit 05; the course does not contain a full functions unit |
| Vectors | Add `[2, 1]` and `[3, -1]`; explain what the two entries represent | Unit 05 vector notes |
| Matrices | Multiply a 2 by 2 matrix by a two-value vector and check the dimensions first | Unit 05 matrix examples |
| Probability | Explain the difference between `P(A)` and `P(A given B)` using a concrete event | Unit 06 probability notes |
| Descriptive statistics | Compare mean and median for `[2, 3, 3, 4, 20]` | Unit 06 summary-statistics notes |
| Statistical inference | Explain why a confidence interval is not a probability statement about a fixed parameter after the interval is observed | Unit 06 and Unit 08 assessment |
| Derivatives | Differentiate `f(x) = x^2` and state the slope at `x = 3` | Unit 05 calculus refresher or a short calculus reference |
| Gradients | Describe how a gradient points toward increasing values of a differentiable function | Unit 15 mathematical intuition |
| Optimisation | Explain why gradient descent moves opposite the gradient when minimising a loss | Units 07 and 15 |

## Suggested progression

1. **Before Level 1 Unit 05:** review algebra, functions, coordinate plots, and arithmetic with vectors.
2. **Before Unit 06:** review fractions, proportions, averages, basic probability, and distributions.
3. **Before Unit 07:** review vectors, matrices, conditional probability, and sampling variation.
4. **Before Level 2:** repeat the readiness checklist and review any item marked not yet. The tree and ensemble units still need sound validation and evaluation reasoning.
5. **Before Level 3:** review derivatives, gradients, matrix multiplication, and optimisation. Work through a small numeric example before relying on a framework.
6. **Before Level 4:** review uncertainty, experimental comparisons, and reproducibility. Research practice also requires careful reading and statistical judgement, not only advanced notation.

## Worked optimisation check

Let `L(w) = (w - 3)^2`. Its derivative is `2(w - 3)`. At `w = 1`, the derivative is `-4`, so a small move in the positive direction decreases this loss. Gradient descent subtracts a step-size-scaled gradient. If the step size is too large, the update can overshoot; if it is too small, progress can be slow. This one-dimensional example illustrates the update rule, not the full behaviour of a neural-network optimiser.

## Completion evidence

Keep the checklist, show one worked example from a review area, and record which unit or external reference you used. You are ready to continue when you can explain the idea and use it in a small example. If you can perform the calculation but cannot explain its meaning, review the concept before advancing.

## Limitations

This bridge route is a short self-check and does not replace a full mathematics course. The course team should use learner-pilot evidence to improve the prompts and prerequisite placement.
