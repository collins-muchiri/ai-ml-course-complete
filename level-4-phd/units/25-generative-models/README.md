# Unit 25 — Generative Models

**Level 4 · Unit 25 · Est. 15 h · Prerequisites: Unit 24**

## Overview

Discriminative models draw decision boundaries; generative models learn the *distribution* behind
the data and can draw new samples from it. This unit covers the three families that define modern
generative modeling — GANs, VAEs, and diffusion — plus how to evaluate generative models honestly
and the ethics of deploying them. The lab trains a torch VAE on 2-D make_moons data (ELBO,
reparameterization trick, prior sampling, latent grid), then builds a 2-level toy diffusion model
with epsilon-prediction and a reverse sampling loop, printing losses and sample statistics instead
of plots so every claim is checkable. A guarded optional cell trains a small GAN on MNIST in
Colab.

## Learning objectives

After this unit you can:

- State the generative-vs-discriminative distinction precisely, with examples of each.
- Derive the GAN minimax objective and explain mode collapse and why DCGAN-style constraints help.
- Write the VAE ELBO, explain each of its two terms, and implement the reparameterization trick.
- Explain posterior collapse and when it appears.
- Describe the diffusion forward process q, the learned reverse process, and epsilon-prediction.
- Summarize DDPM's key design choices (T=1000 steps, beta schedules, simplified objective).
- Evaluate generative models with likelihood, FID-style distances, and human evaluation.
- Apply provenance, consent, and watermarking thinking to generative media.

## Theory

- **Generative vs discriminative.** A discriminative model learns P(y|x); a generative model
  learns P(x) (or P(x,y)) well enough to sample. Sampling is the superpower; it is also why
  evaluation is harder — there is no single "accuracy" of a sample.
- **GANs.** A generator G maps noise z to fake samples; a discriminator D scores real vs fake.
  Training solves the minimax game `min_G max_D E[log D(x)] + E[log(1 - D(G(z)))]`. At equilibrium
  the generator's distribution matches the data distribution.
- **Mode collapse.** In practice G often covers only a few data modes — it wins the game locally by
  producing one convincing cluster. Remedies span from minibatch diversity features to Wasserstein
  losses; the failure mode remains the family's signature weakness.
- **DCGAN ideas.** Convolutional generator and discriminator, strided convolutions instead of
  pooling, batch normalization, and removing fully-connected hidden layers made GAN training stable
  enough to become the default recipe for image GANs.
- **VAE.** Maximize the evidence lower bound: `ELBO = E_q[log p(x|z)] - KL(q(z|x) || N(0, I))`.
  The first term rewards reconstruction; the second regularizes the aggregate posterior toward the
  prior, which is exactly what makes prior sampling work at test time.
- **Reparameterization trick.** Write `z = mu + sigma * eps` with `eps ~ N(0, I)` so the sampling
  noise lives outside the computation graph and gradients flow to mu and sigma.
- **Posterior collapse.** With a powerful decoder, the KL term can be driven toward zero and the
  latent ignored — the model becomes an unconditional generator of the decoder. Watch for it when
  decoders are strong relative to data.
- **Diffusion forward process.** q slowly corrupts data with Gaussian noise across T steps; at any
  step t you can sample `x_t` from `x_0` in closed form using the cumulative alpha-bar. With
  T=1000, `x_T` is effectively pure noise.
- **Diffusion reverse process.** A network learns to reverse one noising step at a time. DDPM's
  simplification: train the network to predict the *noise* epsilon that was added (epsilon-
  prediction) with a simple MSE, which is a reweighted variational bound.
- **DDPM highlights.** Fixed beta schedule, shared network across all timesteps (conditioned on t),
  many steps at sampling time, and the insight that a family of gradual denoisers beats a single
  big denoising jump. The lab's 2-level version makes each step visible.
- **Evaluation.** Exact likelihood is computable for VAEs (bound), awkward for GANs; FID-style
  scores compare feature distributions of real vs generated samples; human evaluation remains the
  ground truth for perceptual quality. Always report the protocol alongside the number.
- **Ethics.** The same machinery produces deepfakes. Provenance metadata, watermarking, consent for
  likeness and voice, and misuse policies are engineering requirements for any deployed generator,
  not optional extras.

## Lab walkthrough

Open `25-generative-models.ipynb` and run it top to bottom (PyTorch, offline, ~20 seconds on CPU):

1. **Data (cell 2).** make_moons with `random_state=42`, 1200 train / 300 test; data mean and std
   printed as the reference statistics every sample distribution is judged against.
2. **VAE (cells 3–4).** 2-64-2 encoder and 2-64-2 decoder; ELBO loss = summed MSE reconstruction +
   KL; 300 epochs with Adam; the loss curve printed at checkpoints.
3. **VAE sampling (cells 5–6).** Decode 500 prior draws and compare mean/std per dimension against
   the data statistics; decode a 5x5 grid over the latent square `[-2, 2]^2` to inspect latent
   structure numerically. Expect the classic VAE signature: sample spread smaller than the data's.
4. **Toy diffusion (cells 7–8).** Two noise levels (`abar = [0.9, 0.5]`); a small MLP conditioned
   on the level one-hot learns epsilon-prediction by MSE; 1200 steps with checkpoint losses.
5. **Diffusion sampling (cells 9–10).** Reverse loop from pure noise with deterministic
   DDIM-style steps; per-step and final statistics printed next to the VAE and data columns.
6. **Optional GAN (cell 12).** Fully guarded: without torchvision or offline it prints a skip
   message; in Colab it trains a small generator/discriminator pair on MNIST for 128 steps.

Typical outcome: diffusion samples match the data spread noticeably better than VAE samples even
at 2 levels, while both shrink relative to the data — the printed statistics make the "VAE blur,
GAN mode collapse, diffusion coarseness" discussion concrete.

## Tools

- PyTorch (CPU suffices), scikit-learn `make_moons`.
- Optional, guarded: torchvision + MNIST for the GAN cell (Colab recommended).
- Papers as primary sources: GAN https://arxiv.org/abs/1406.2661 , VAE
  https://arxiv.org/abs/1312.6114 , DDPM https://arxiv.org/abs/2006.11239

## Video lessons

| Lesson | Channel | Link / how to find |
|---|---|---|
| Denoising Diffusion Probabilistic Models paper review — forward/reverse process and epsilon-prediction explained | Channel: Yannic Kilcher — search: "Denoising Diffusion Probabilistic Models paper review" | search phrase |
| GAN paper review (optional, the original adversarial idea) | Channel: Yannic Kilcher — search: "Generative Adversarial Networks paper review" | search phrase |
| Stanford CS25: Transformers United — talks on transformer-based generative models | Stanford | https://web.stanford.edu/class/cs25/ |

## Exercises

1. **Five-level diffusion** — Extend the toy diffusion model from 2 noise levels (`abar = [0.9, 0.5]`) to 5 (e.g., `[0.95, 0.85, 0.7, 0.5, 0.25]`), keeping the level-conditioned MLP, MSE epsilon-prediction, and reverse loop structure from the lab. Compare the final sample mean/std against both the 2-level model and the printed data reference statistics, and state whether a finer schedule closes the spread gap.
2. **Latent-dimension ablation** — Retrain the VAE twice with the latent dimension changed to 1 and to 4, holding everything else fixed. Report reconstruction loss, KL term, and prior-sample statistics for all three latent sizes, and explain the trade-off you observe between reconstruction fidelity and sample spread.
3. **Honest evaluation drill** — Add a distributional check on top of the printed means and stds: run `scipy.stats.ks_2samp` per dimension between each model's 500 prior samples and the 300 test points, for the VAE and the toy diffusion model. Write three sentences judging which family is closest to the data under your protocol — and name one classic failure mode (blur, mode collapse, coarseness) that a per-dimension KS statistic cannot see.

Revisit [assessment.md](assessment.md) after attempting each exercise — its answer key shows the reasoning pattern expected.

## Project

Complete `project/README.md` — **Toy generative lab**. Ship the VAE and diffusion demos as clean
scripts, add a written comparison of what each model learns on moons, and document the failure
modes you actually observed in your logs.

## Assessment

`assessment.md` holds a 10-question knowledge quiz (objectives, ELBO, reparameterization, mode
collapse, epsilon-prediction, evaluation, ethics), three practical tasks, the answer key, and the
grading rubric (quiz 40, practicals 45, code quality 15; pass at 70).

## Files in this unit

- [README.md](README.md) — this file
- [25-generative-models.ipynb](25-generative-models.ipynb) — VAE + toy diffusion lab with printed statistics
- [assessment.md](assessment.md) — quiz, practicals, answer key, rubric
- [project/README.md](project/README.md) — Toy generative lab project spec

## Further reading

- GAN — Generative Adversarial Networks: https://arxiv.org/abs/1406.2661
- VAE — Auto-Encoding Variational Bayes: https://arxiv.org/abs/1312.6114
- DDPM — Denoising Diffusion Probabilistic Models: https://arxiv.org/abs/2006.11239
- Adam (the optimizer used by every model in this lab): https://arxiv.org/abs/1412.6980
- PyTorch documentation: https://pytorch.org/docs/stable/
- Hugging Face Transformers documentation (diffusion models in practice):
  https://huggingface.co/docs/transformers
