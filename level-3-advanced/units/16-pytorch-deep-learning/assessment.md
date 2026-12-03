# Unit 16 , Assessment

## Knowledge quiz

1. `optimizer.zero_grad()` is needed each step because gradients:
   - A) Are reset automatically by backward()
   - B) Accumulate across backward() calls
   - C) Are stored on the optimizer's device
   - D) Shrink the learning rate

2. `loss.backward()` computes gradients by:
   - A) Numerical central differences
   - B) Walking the recorded autograd graph in reverse
   - C) Re-running the forward pass per parameter
   - D) Finite differences on the loss

3. A `Dataset` must implement:
   - A) `fit` and `transform`
   - B) `__len__` and `__getitem__`
   - C) `forward` and `backward`
   - D) `train` and `eval`

4. `model.eval()` affects which layers?
   - A) None , it is only a flag for logging
   - B) Linear layers only
   - C) Layers with train/inference behavior like Dropout and BatchNorm
   - D) Only the loss function

5. Moving a model to GPU but not its input tensors causes:
   - A) Silent wrong results
   - B) A device-mismatch runtime error
   - C) Automatic transfer of inputs
   - D) Slower CPU execution

6. Compared with plain SGD, Adam:
   - A) Never needs a learning rate
   - B) Adapts per-parameter step sizes from gradient moment estimates
   - C) Requires batch size 1
   - D) Removes the need for weight init

7. `state_dict` is preferred over pickling the whole model because it:
   - A) Trains faster
   - B) Stores only parameter tensors, surviving code refactors and device moves
   - C) Compresses the model
   - D) Includes the optimizer only

8. The overfit-a-single-batch sanity check verifies:
   - A) Hyperparameter choice
   - B) That the model architecture is deep enough
   - C) That the training loop can drive loss down on memorizable data
   - D) GPU memory limits

9. `torch.no_grad()` during evaluation exists to:
   - A) Prevent gradient graph construction and save memory/time
   - B) Freeze the learning rate
   - C) Disable dropout only
   - D) Reset the dataloader

10. `DataLoader(..., shuffle=True)` reshuffles:
   - A) Once at construction
   - B) Every epoch (each full iteration)
   - C) Every epoch only if seeded
   - D) Never , shuffle happens in Dataset

## Practical tasks

1. **Break it, then fix it.** Take the lab's training loop and deliberately
   remove `opt.zero_grad()`. Record what happens to loss over 3 epochs and
   explain the observed curve in 2-3 sentences (gradients accumulate across
   steps).

2. **Optimizer shootout.** Train the digits MLP for 5 epochs three times with
   SGD (lr 0.1), SGD+momentum 0.9 (lr 0.1), and Adam (lr 1e-3), same seed.
   Tabulate final test accuracy and write one sentence on the outcome.

3. **Checkpoint service.** Extend the save/load cell: save the best model by
   test accuracy during training (evaluate every epoch), reload it at the
   end, and print both the best epoch and the reloaded accuracy. Assert the
   reloaded accuracy equals the best recorded value.

## Answer key

1. B , PyTorch accumulates into `.grad`; zeroing prevents summing across steps.
2. B , autograd replays the recorded operations in reverse, applying the chain rule.
3. B , `__len__` and `__getitem__` are the only Dataset requirements.
4. C , Dropout randomness and BatchNorm statistics differ between modes.
5. B , mixing devices raises a runtime error; tensors must share the device.
6. B , Adam estimates first/second gradient moments per parameter (Kingma & Ba, 2014).
7. B , a dict of tensors is robust to refactors, portable, and device-mappable.
8. C , if one batch cannot be memorized, the loop/model/optimizer is buggy.
9. A , no graph is built during inference, saving memory and compute.
10. B , each iteration over the DataLoader applies a fresh permutation.

## Grading rubric

| Component | Points | What earns full credit |
|---|---|---|
| Knowledge quiz (10 x 4) | 40 | 8+ correct |
| Practical 1: zero_grad experiment | 15 | Divergent/erratic loss observed and correctly explained |
| Practical 2: optimizer shootout | 15 | Seeded runs, table of accuracies, sound conclusion |
| Practical 3: best-checkpoint service | 15 | Best epoch tracked, round trip asserted |
| Code quality | 15 | Seeded, device-safe, eval mode used, no leaked state |
| **Total** | **100** | **Pass >= 70** |
