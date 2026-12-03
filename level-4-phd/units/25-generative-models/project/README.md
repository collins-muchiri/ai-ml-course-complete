# Unit 25 Project - Toy Generative Lab

## Goal

Convert the notebook into a small, clean generative modeling suite: implement the VAE and the toy
diffusion demo as importable scripts with a shared data module, run both on make_moons, and write
a comparison of what each model learns - grounded in printed statistics, not vibes. Document the
failure modes you actually observe, in reproduction-log format.

## Dataset

scikit-learn `make_moons` (offline), `random_state=42`, 1200 train / 300 test, standardized
reference statistics printed once and reused by every script. Optional guarded MNIST GAN keeps its
Colab marker.

## Requirements

- [ ] `data.py` - make_moons loader returning the same split and reference statistics as the notebook
- [ ] `vae.py` - VAE with ELBO training loop, CLI flag for epochs and latent dimension, printed loss checkpoints and sample statistics
- [ ] `diffusion.py` - toy epsilon-prediction diffusion (2 or 3 levels via CLI flag), training losses and reverse-sampling statistics printed
- [ ] `compare.md` - the written comparison: what each model learns on moons, using the printed mean/std tables as evidence
- [ ] Failure-mode log: at least 3 observed or demonstrated failure modes (VAE blur/shrinkage, 2-level diffusion coarseness, GAN mode collapse if you run the optional cell), each with the numbers that show it
- [ ] One command reproduces everything (`python vae.py && python diffusion.py`), seeds fixed, no plotting required
- [ ] Any download-dependent path stays guarded and marked Colab
- [ ] Ethics note (100+ words): provenance, watermarking, and consent for generative media

## Deliverables

- `data.py`, `vae.py`, `diffusion.py` - clean, documented, runnable scripts
- `compare.md` - the comparison writeup with the statistics tables
- `failure_modes.md` - the observed failure modes with evidence and a short ethics note
- `README.md` - one-paragraph usage guide for the suite

## Rubric

| Criterion | Points | Evidence |
|---|---|---|
| Script correctness | 20 | Both models train and sample; losses/statistics printed as specified |
| Shared data module | 10 | Same split and reference statistics across scripts |
| Comparison writeup | 25 | Claims tied to printed statistics; both models' behavior explained |
| Failure-mode documentation | 20 | 3+ modes with numeric evidence; honest reporting |
| Reproducibility | 15 | One-command run, fixed seeds, guarded downloads |
| Ethics note | 10 | Provenance/watermark/consent addressed concretely |
| **Total** | **100** | **Pass at 70** |
