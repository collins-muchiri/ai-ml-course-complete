# Unit 19 Project , Attention explorer

## Goal

Implement **multi-head scaled dot-product attention entirely from scratch**
(no `nn.MultiheadAttention`), prove it correct with unit tests, and write an
explainer README containing your own worked numeric example. The test suite
is the deliverable's spine: shapes, masking, and equivalence to a reference
must all be asserted.

## Dataset

No external data. You generate:
1. a toy tensor batch `(B=2, T=6, d_model=16)` with `torch.manual_seed(42)`,
2. a hand-computed numeric example (below) that your README walks through
   step by step.

## Requirements

- [ ] Implement `scaled_dot_product_attention(Q, K, V, mask=None)` from
      scratch: scores, sqrt(d_k) scaling, optional masking with -inf,
      softmax, weighted values. Handle batched `(B, h, T, d_k)` inputs.
- [ ] Implement `MultiHeadAttention(d_model, h)` with separate W_Q, W_K,
      W_V, W_O projections, head split via view/transpose (no loops over
      heads), concat, and output projection.
- [ ] Unit tests (pytest style, runnable with or without pytest like the
      Unit 22 pattern):
  - output shape `(B, T, d_model)` and weights shape `(B, h, T, T)`;
  - attention rows sum to 1 (allclose to 1.0);
  - causal mask: all strictly-upper-triangle weights are exactly 0;
  - invariance: with identity projections, `MHA(x) == attention(x, x, x)`
    up to the W_O path (assert the no-op equivalence);
  - permutation equivariance without mask: permute T, outputs permute the
    same way.
- [ ] Equivalence check: compare your implementation against
  `torch.nn.functional.scaled_dot_product_attention` (the fused reference)
  on the same inputs and assert agreement within 1e-5.
- [ ] README with a **worked numeric example**: take a 2x3 d_k=2 example,
  write out Q, K, V by hand, compute scores, the sqrt(d_k) scaling, softmax
  weights, and the output vector , all numbers yours, computed manually
  (calculator fine, LLM not).
- [ ] Include an ASCII diagram of the multi-head data flow with shapes on
  every arrow.

## Deliverables

1. `attention.py` , the two functions/classes.
2. `test_attention.py` , the test suite (pytest-compatible, plus the
   fallback runner pattern from Unit 22 if you wish).
3. `README.md` , worked numeric example, ASCII shape diagram, and a short
   section: three things that surprised you while implementing (e.g., where
   -inf interacts with softmax, why contiguous() is needed, head shape
   order).

## Rubric

| Criterion | Points |
|---|---|
| Attention math correct (scaling, masking, softmax, values) | 25 |
| Multi-head wrapper correct (projections, split/concat, W_O) | 20 |
| Test suite covers shapes, row-sum, causal zeros, equivalence | 25 |
| Fused-reference equivalence check passes (<= 1e-5) | 10 |
| README: correct hand-worked numeric example | 15 |
| README: shape diagram + honest surprises section | 5 |
| **Total** | **100** |
