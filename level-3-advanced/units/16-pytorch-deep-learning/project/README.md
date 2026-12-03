# Unit 16 Project — From scratch to torch

## Goal

Port the Unit 15 NumPy 2-layer MLP to PyTorch on the **same two-spiral
dataset**, train both under identical conditions, and write a short
migration-notes README. The deliverable is not the model — it is the
demonstration that you understand exactly what the framework replaced.

## Dataset

The two-spiral synthetic dataset from Unit 15 (200 points, 2 classes, noise
0.15), generated in-code with `np.random.seed(42)` — identical function, so
both implementations see literally the same data.

## Requirements

- [ ] Reuse (or re-derive) the spiral generator; seed NumPy with 42.
- [ ] NumPy baseline: your Unit 15 implementation (init, forward, backward,
      GD), full-batch, fixed epochs (e.g., 2500), lr 0.5.
- [ ] PyTorch port: `nn.Module` with the same 2 -> 32 -> 2 shape and ReLU,
      trained with SGD (not Adam) at the same lr for the same epochs — you
      are comparing implementations, not optimizers.
- [ ] Same seed discipline: `torch.manual_seed(42)` and matching init
      philosophy (Kaiming for the torch version).
- [ ] Log training loss for both every 100 epochs into two lists; print a
      side-by-side table at epochs 100, 500, 1000, 1500, 2000, 2500 with
      loss and accuracy columns.
- [ ] Report final accuracies and note any gap; if they differ by more than
      a few points, investigate (init scale? lr semantics? normalization?) —
      document what you found, even if unresolved.
- [ ] Wrap torch usage so the script prints a clear message when torch is
      missing (mirror the lab's guarded-import pattern).
- [ ] Write `MIGRATION_NOTES.md` (see Deliverables) with a line-by-line
      mapping numpy -> torch.

## Deliverables

1. `spirals_numpy.py` — the NumPy reference implementation (from Unit 15).
2. `spirals_torch.py` — the PyTorch port.
3. `compare.py` — runs both, prints the side-by-side table.
4. `MIGRATION_NOTES.md` — must include:
   - a mapping table (e.g., `params dict -> nn.Parameter`,
     `hand-derived backward -> loss.backward()`,
     `manual softmax+CE -> nn.CrossEntropyLoss`),
   - what disappeared entirely (your ~20 lines of backprop),
   - what PyTorch adds that NumPy did not have (device handling, batching,
     free graph building),
   - the convergence comparison and your explanation of any gap,
   - 3 sentences on when writing it from scratch is still worth it
     (teaching, research sanity checks, exotic layers).

## Rubric

| Criterion | Points |
|---|---|
| NumPy baseline reproduces Unit 15 results (seeded) | 15 |
| PyTorch port: correct Module, SGD, same data/epochs | 20 |
| Fair comparison protocol (same seed, lr, epochs, data) | 15 |
| Side-by-side convergence table in output/README | 15 |
| Migration notes: mapping table + what disappeared | 20 |
| Migration notes: analysis of gaps + when scratch wins | 10 |
| Code quality: guarded imports, readable, seeded | 5 |
| **Total** | **100** |
