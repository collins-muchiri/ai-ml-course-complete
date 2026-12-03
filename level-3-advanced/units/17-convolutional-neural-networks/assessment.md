# Unit 17 , Assessment

## Knowledge quiz

1. A 3x3 convolution with padding=1 and stride=1 on an 8x8 image outputs:
   - A) 6x6
   - B) 8x8
   - C) 10x10
   - D) 4x4

2. Stride-2 convolution on a 16x16 input produces a map of size (kernel 3,
   padding 1):
   - A) 16x16
   - B) 15x15
   - C) 8x8
   - D) 32x32

3. Weight sharing in CNNs means:
   - A) All layers share one weight matrix
   - B) The same kernel weights are applied at every spatial position
   - C) Weights are shared between training and test
   - D) Two models share gradients

4. After conv(3x3, pad 1) -> maxpool(2) -> conv(3x3, pad 1), a conv2 neuron
   sees approximately this input region:
   - A) 3x3 pixels
   - B) 5x5 pixels
   - C) 8x8 pixels
   - D) 2x2 pixels

5. BatchNorm differs between train and eval because:
   - A) It uses batch statistics in training and running statistics in eval
   - B) It only exists at eval time
   - C) It doubles the learning rate during training
   - D) It is deterministic in training

6. ResNet's residual connection adds:
   - A) The input x to the block output F(x)
   - B) Dropout noise to activations
   - C) An extra softmax layer
   - D) Batch statistics to weights

7. Horizontal flip augmentation is usually inappropriate for:
   - A) Photos of animals
   - B) Handwritten digits
   - C) Medical scans
   - D) Landscape photos

8. In feature-extraction transfer learning, the trainable parameters are:
   - A) The entire backbone
   - B) Only the new classification head
   - C) Only the first conv layer
   - D) Zero , no training happens

9. For tabular business data with 50 numeric features, the better choice is:
   - A) A CNN over reshaped rows
   - B) Gradient-boosted trees
   - C) A 3D convolution over the features
   - D) Max pooling over the columns

10. Dilation in a convolution:
    - A) Shrinks the output spatially
    - B) Spreads kernel taps to widen the receptive field without new weights
    - C) Adds channels
    - D) Normalizes activations

## Practical tasks

1. **Receptive-field audit.** For the lab's `SmallCNN` (conv3x3-pad1 -> pool2
   -> conv3x3-pad1 -> pool2), write out the receptive field of each stage and
   of one FC input, showing the arithmetic. Then propose (no training needed)
   one change that would double the effective field.

2. **Kernel forensics.** Replace the lab's Sobel kernel with two of your own
   hand-written 3x3 kernels (e.g., vertical edge, blur). Run them over a few
   digit images via `F.conv2d` and describe, from the printed statistics,
   what pattern each kernel detects.

3. **Wrong-tool argument.** Write a 5-8 sentence justification for a team
   that wants to use a CNN on a 200-column tabular churn dataset, naming the
   structure CNNs exploit (locality + sharing), why tabular data lacks it,
   and the alternative you recommend from earlier units.

## Answer key

1. B , padding 1 preserves spatial size for 3x3 stride-1 convolutions.
2. C , stride 2 halves each dimension (with floor rounding).
3. B , one filter's weights are reused at all positions, giving translation robustness.
4. B , the pool doubles conv1's 3x3 view to 5x5 before conv2's own 3x3 taps.
5. A , batch statistics during training; frozen running statistics at inference.
6. A , y = F(x) + x lets gradients bypass layers and fixes degradation at depth.
7. B , flipping a 6 makes a 9; digit classes are not left-right symmetric.
8. B , frozen backbone, freshly initialized and trained head only.
9. B , tabular features have no spatial locality or translation structure; trees win.
10. B , dilation inserts gaps between taps, widening view at no parameter cost.

## Grading rubric

| Component | Points | What earns full credit |
|---|---|---|
| Knowledge quiz (10 x 4) | 40 | 8+ correct |
| Practical 1: receptive-field audit | 15 | Correct arithmetic + a valid doubling proposal |
| Practical 2: kernel forensics | 15 | Two working kernels, correct pattern descriptions |
| Practical 3: wrong-tool argument | 15 | Locality/sharing named, tabular mismatch argued, alternative given |
| Code quality | 15 | Seeded, reuses lab helpers, no plots required, clean prints |
| **Total** | **100** | **Pass >= 70** |
