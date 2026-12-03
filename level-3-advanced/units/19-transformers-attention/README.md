# Unit 19 — Transformers & Attention

**Level 3 · Unit 19 · Est. 14 h · Prerequisites: Unit 18**

## Overview

The transformer is the architecture behind BERT, GPT, and everything since:
it replaced recurrence with **attention**, a differentiable lookup where
every token decides, for itself, which other tokens matter. This unit builds
attention from first principles in PyTorch — scaled dot-product, causal
masking, multi-head wrapping, positional encoding, and a full pre-LN block —
then assembles them into a 1-block mini-GPT skeleton. Nothing is trained;
the goal is that you can implement and unit-test attention from scratch,
which is exactly the project.

## Learning objectives

By the end of this unit you can:

- Explain the seq2seq bottleneck that attention originally solved.
- Write the scaled dot-product attention equation and interpret Q, K, V.
- Explain why scores are scaled by sqrt(d_k) and what happens without it.
- Implement causal masking and explain why decoders need it.
- Implement multi-head attention from scratch and account for every shape
  from `(B, T, d_model)` through heads `(B, h, T, d_head)` and back.
- Describe sinusoidal positional encoding and why attention needs position
  information at all.
- Assemble a transformer block (attention + MLP, residuals, pre-LayerNorm)
  and explain each component's role.
- Contrast the encoder (BERT) and decoder (GPT) paradigms and their training
  objectives.
- Explain BPE tokenization and why subwords beat words and characters.
- Name the scaling levers (depth, width, heads, context, data) that turn a
  toy GPT into GPT-2/3-class models.

## Theory

**The seq2seq bottleneck.** Pre-attention sequence-to-sequence models
compressed an entire input sequence into one fixed-size vector, which the
decoder had to decode from — a lossy bottleneck for long inputs. Attention
(Bahdanau-style) let the decoder look back at *all* encoder states with
learned weights; "Attention Is All You Need" (2017) then removed recurrence
entirely.

**The attention equation.** For query Q, key K, value V:

```text
Attention(Q, K, V) = softmax( Q K^T / sqrt(d_k) ) V
```

Each query compares itself against every key (dot product), the softmax
normalizes comparisons into weights summing to 1 per row, and the output is
the weighted sum of values. Dividing by `sqrt(d_k)` matters: dot products of
d_k-dimensional random vectors have variance ~d_k, and softmax saturates on
large-magnitude inputs, so the scale keeps gradients healthy (without it,
one key can hog all the weight early in training).

**Q/K/V projections.** x is projected by learned matrices W_Q, W_K, W_V.
Roles differ: a query is "what I'm looking for", a key is "what I offer for
matching", a value is "what I contribute if selected". The asymmetry is why
three matrices, not one.

**Multi-head.** One attention averages everything into a single subspace.
Multi-head attention projects to h smaller heads (d_model/h each), runs
attention in parallel per head, concatenates, and projects back with W_O.
Heads specialize (syntax, coreference, positions); 8 heads at d_head=8
outperform 1 head at d_model=64. In PyTorch the per-head run is a batched
matmul — shape `(B, h, T, d_head)` — not a Python loop.

**Positional encoding.** Attention is permutation-invariant; shuffling
tokens shuffles outputs. Order must be injected: the original paper adds
sinusoids `PE(pos, 2i) = sin(pos/10000^(2i/d))`, `PE(pos, 2i+1) =
cos(...)` — fixed, extrapolating, and linearly related for relative offsets
(learned absolute embeddings and rotary encodings are modern variants).

**Blocks: residual + LayerNorm.** A transformer block = multi-head
attention + position-wise MLP (expand 4x, nonlinearity, project back), each
wrapped in a residual connection `x + Sublayer(LN(x))`. Residuals give
gradients a highway (the ResNet idea from Unit 17); LayerNorm stabilizes
activation scale. Pre-LN (normalize inside the branch) trains more stably
than the original post-LN and is standard in GPT-style models.

**Encoder vs decoder.** Encoders see all positions bidirectionally (no
causal mask) and are trained with masked-language modeling — predict
randomly hidden tokens (BERT's objective, paper in Further Reading): great
for understanding tasks. Decoders apply the causal mask and are trained
autoregressively — predict the next token from the prefix (GPT): great for
generation. Same equation, different mask and objective.

**BPE tokenization.** Byte-pair encoding merges the most frequent adjacent
symbol pairs iteratively: frequent words become single tokens, rare words
split into common subwords. Subwords give a bounded vocabulary with no
out-of-vocabulary tokens and sensible handling of typos and morphological
variants — exactly the robustness character n-grams gave you in Unit 18, now
learned from data.

**Scaling hints.** From the toy skeleton to GPT-2 (124M): scale d_model,
heads, layers, context length, and data; LayerNorm placement and init get
careful; training objectives stay the same next-token prediction. Karpathy's
build-GPT video (see lessons) walks every step of this scaling in miniature.

## Lab walkthrough

`19-transformers-attention.ipynb` (guarded torch import; all cells degrade to skip messages
without it; CPU-only, nothing trained):

1. **Scaled dot-product attention** — implemented in six lines on a toy
   batch `(B=2, T=4, D=8)`; prints score/weight shapes and shows rows sum
   to 1.
2. **Causal mask** — lower-triangular bool mask, masked_fill with -inf;
   asserts future weights are exactly 0 and rows still sum to 1.
3. **Multi-head attention from scratch** — `MultiHeadAttention` class (no
   `nn.MultiheadAttention`); prints in/out shapes, per-head weight shapes
   `(B, h, T, T)`, and per-head rows showing heads disagree.
4. **Positions + block** — sinusoidal encoding function (prints shapes), a
   pre-LN `TransformerBlock` with residuals; forward shape check.
5. **Mini-GPT skeleton** — embeddings + pos-emb + 1 block + LN + LM head;
   untrained forward on random token ids; parameter count printed; notes
   the bridge to Unit 20.

## Tools

- Python 3.10+, PyTorch (CPU build suffices — no training here).
- No downloads, no GPU, no datasets.

## Video lessons

| Lesson | Channel | Link / how to find |
|---|---|---|
| Transformer neural networks, debunked step by step | StatQuest | https://www.youtube.com/watch?v=zxQytk8KZyY |
| Let's build GPT from scratch (train the exact skeleton you built here) | Andrej Karpathy | https://www.youtube.com/watch?v=kCc8FmEb1nY |

## Exercises

1. **Remove the scale** — Delete the `1/sqrt(d_k)` factor from the lab's six-line attention, re-run it on the toy `(B=2, T=4, D=8)` batch, then repeat with `D=64` to amplify the effect. Keep the assert that rows sum to 1, print the weight rows before and after, and explain the softmax saturation described in Theory.
2. **Permutation probe** — Verify that the lab's `MultiHeadAttention` (before positional encoding) is permutation-equivariant: shuffle the token dimension of the input, run the forward pass, unshuffle the outputs, and assert they match the originals. Then add the sinusoidal encoding from stage 4, show the assertion now fails, and state why position information must be injected.
3. **Greedy generation from the skeleton** — Extend the mini-GPT skeleton to two pre-LN blocks and implement 10 steps of greedy autoregressive decoding from a random start token, applying the causal mask at every step. Assert each step's shapes, confirm future-position attention weights are exactly 0, and name the Unit 20 component this hand-rolled forward pass corresponds to.

Revisit [assessment.md](assessment.md) after attempting each exercise — its answer key shows the reasoning pattern expected.

## Project

**Attention explorer** — implement multi-head attention from scratch with
unit tests for shapes and causal masking, plus an explainer README
containing your own worked numeric example — see
[`project/README.md`](project/README.md).

## Assessment

Ten multiple-choice questions plus three practical tasks, with an answer key
and a 100-point rubric (pass >= 70) — see
[`assessment.md`](assessment.md).

## Files in this unit

- [`README.md`](README.md) — this file
- [`19-transformers-attention.ipynb`](19-transformers-attention.ipynb) — attention lab (guarded, CPU-only)
- [`assessment.md`](assessment.md) — quiz, practical tasks, answer key, rubric
- [`project/README.md`](project/README.md) — "Attention explorer" project spec

## Further reading

- Vaswani et al., "Attention Is All You Need" (2017):
  https://arxiv.org/abs/1706.03762
- Devlin et al., BERT (2018): https://arxiv.org/abs/1810.04805
