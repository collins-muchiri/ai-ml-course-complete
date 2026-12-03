# Unit 25 , Assessment

## Knowledge quiz

Answer from the unit README and notebook. One correct option per question.

1. The fundamental difference between generative and discriminative models is:
   - A) Generative models are always deeper
   - B) Generative models learn the data distribution well enough to sample from it
   - C) Discriminative models cannot be evaluated
   - D) Generative models need no training data

2. The GAN training objective is:
   - A) A reconstruction loss plus a KL term
   - B) A minimax game between generator and discriminator
   - C) A maximum-likelihood objective on the data
   - D) An autoregressive cross-entropy

3. Mode collapse refers to:
   - A) The discriminator becoming perfect
   - B) The generator covering only a subset of the data modes
   - C) The latent space growing unbounded
   - D) The loss exploding to NaN

4. In the VAE ELBO, the KL term `KL(q(z|x) || N(0, I))` exists mainly to:
   - A) Improve reconstruction sharpness
   - B) Keep the aggregate posterior near the prior so test-time sampling works
   - C) Reduce parameter count
   - D) Prevent the discriminator from winning

5. The reparameterization trick is needed because:
   - A) Gaussian variables have infinite support
   - B) Gradients cannot flow through a plain sampling operation in the computation graph
   - C) It regularizes the decoder
   - D) It makes the KL term zero

6. Posterior collapse in VAEs happens when:
   - A) The encoder learns a deterministic mapping
   - B) The KL goes to zero and the decoder ignores the latent code
   - C) The decoder overfits the training set
   - D) The prior variance is too large

7. In DDPM, the training network predicts:
   - A) The clean data x0 directly, always
   - B) The noise epsilon that was added at each step
   - C) The cumulative alpha-bar
   - D) The discriminator score

8. Why does diffusion use many small denoising steps rather than one big step?
   - A) It uses less memory
   - B) Gradual reversal of a slowly noised chain is easier to learn and more stable
   - C) Small steps require a bigger model
   - D) One step is mathematically impossible

9. FID-style evaluation compares:
   - A) Generated vs real images pixel-by-pixel
   - B) Feature distributions of generated vs real samples
   - C) Generator and discriminator losses
   - D) Training and validation losses

10. Which is an appropriate engineering response to deepfake risk when shipping a generator?
    - A) Ship with provenance/watermarking and usage policies built in
    - B) Assume users will behave
    - C) Disable the loss function
    - D) Keep the model weights secret only

## Practical tasks

1. **Latent dimension.** Retrain the lab VAE with `latent=1` and with `latent=8`; print sample
   statistics for both and write two sentences on what changes in the blur/spread signature.

2. **KLD balance.** Multiply the KL term by 0.1 in one run and by 10 in another; record the ELBO
   components and sample statistics, then state which setting shows the more collapsed posterior.

3. **Diffusion depth.** Extend the toy diffusion to 3 noise levels (add `abar=0.7` between 0.9 and
   0.5), retrain, resample, and report whether the sample std moves closer to the data std.

## Answer key

1. B , Generative models model the distribution and can produce new samples.
2. B , GANs are defined by the adversarial minimax objective.
3. B , The generator finds a few convincing modes and ignores the rest.
4. B , The KL ties the aggregate posterior to the prior, enabling prior sampling.
5. B , Sampling is non-differentiable; reparameterization routes gradients through mu and sigma.
6. B , Posterior collapse is the latent being ignored with KL near zero.
7. B , DDPM trains an epsilon-predictor with MSE against the added noise.
8. B , Many gradual steps approximate the reverse process stably.
9. B , FID-style metrics compare feature distributions of real and generated sets.
10. A , Provenance, watermarking, and policies are part of responsible deployment.

## Grading rubric

| Component | Points | Notes |
|---|---|---|
| Knowledge quiz (10 questions) | 40 | 4 points per correct answer |
| Practical 1 , latent dimension study | 15 | Both variants trained; statistics and interpretation present |
| Practical 2 , KL weight study | 15 | ELBO components recorded; collapse reasoning correct |
| Practical 3 , 3-level diffusion | 15 | Implementation correct; before/after statistics compared |
| Code quality | 15 | Notebook/scripts rerun top to bottom; seeds fixed; guarded cells intact |
| **Total** | **100** | **Pass at 70** |
