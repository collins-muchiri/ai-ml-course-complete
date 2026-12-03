# Unit 19 - Assessment

## Knowledge quiz

1. The original seq2seq bottleneck was:
   - A) Softmax saturation
   - B) Compressing the whole input sequence into one fixed-size vector
   - C) Too many attention heads
   - D) Missing positional encodings

2. Dividing attention scores by sqrt(d_k) prevents:
   - A) Overfitting
   - B) Softmax saturation from large-magnitude dot products
   - C) GPU memory overflow
   - D) Dead ReLUs

3. In attention, the "value" vectors represent:
   - A) What each position offers for matching
   - B) What each position contributes to the output if attended to
   - C) The model's vocabulary
   - D) Position indices

4. A causal mask forces each position to attend only to:
   - A) Itself
   - B) Earlier and current positions
   - C) Later positions
   - D) Even-indexed positions

5. Multi-head attention with d_model=64, h=8 uses per-head dimension:
   - A) 64
   - B) 8
   - C) 32
   - D) 512

6. Attention is permutation-invariant, so transformers need positional
   encoding because:
   - A) It speeds up training
   - B) Word order carries meaning and would otherwise be invisible
   - C) LayerNorm requires positions
   - D) Softmax needs offsets

7. BERT's training objective is:
   - A) Next-token prediction with a causal mask
   - B) Masked language modeling over bidirectional context
   - C) Image classification
   - D) Reinforcement learning from human feedback

8. BPE tokenization's main advantage is:
   - A) Smaller models
   - B) Bounded vocabulary with no out-of-vocabulary words via subwords
   - C) Perfect multilingual grammar
   - D) Removing the need for attention

9. Pre-LN transformer blocks normalize:
   - A) After the residual addition
   - B) Inside each branch, before the sublayer
   - C) Only the embeddings
   - D) The final logits only

10. The position-wise MLP in a transformer block operates:
    - A) Across sequence positions jointly
    - B) On each token independently (with a 4x expansion and projection back)
    - C) Only on the first token
    - D) On attention weights

## Practical tasks

1. **Shape audit.** For `(B=3, T=5, d_model=16, h=4)`, write the shape of
   the Q/K/V projections, the per-head attention weights, the concatenated
   head outputs, and the final `W_O` output. Verify each by instantiating
   the lab's `MultiHeadAttention` and printing the shapes.

2. **Mask forensics.** Zero out the causal mask (pass `mask=None`) in the
   toy attention and compare the weights: report which entries changed and
   explain in 3 sentences what a trained decoder would do wrong without the
   mask.

3. **Scale experiment.** In the toy attention, set `d_k` scaling to 1
   (remove `sqrt(d_k)`). Print the resulting weight rows for a random batch;
   identify the most extreme row (max weight) and explain the saturation
   you observe relative to the scaled version.

## Answer key

1. B - the encoder summarized everything into a single vector the decoder consumed.
2. B - unscaled dot products grow with dimension and drive softmax into saturation.
3. B - values are the content mixed into the output, weighted by attention.
4. B - decoding must not peek at the future; the mask is lower-triangular.
5. B - d_model/h = 64/8 = 8.
6. B - attention itself is order-blind, so position must be injected explicitly.
7. B - BERT predicts masked tokens using full bidirectional context.
8. B - subwords bound the vocabulary while covering any new word.
9. B - pre-LN normalizes inputs to each sublayer, training more stably.
10. B - the MLP is applied per token position after mixing via attention.

## Grading rubric

| Component | Points | What earns full credit |
|---|---|---|
| Knowledge quiz (10 x 4) | 40 | 8+ correct |
| Practical 1: shape audit | 15 | All shapes correct and verified by printed output |
| Practical 2: mask forensics | 15 | Changes identified; leak consequences explained |
| Practical 3: scale experiment | 15 | Extreme rows shown; saturation explained |
| Code quality | 15 | Seeded, reuses lab code, clean asserts |
| **Total** | **100** | **Pass >= 70** |
