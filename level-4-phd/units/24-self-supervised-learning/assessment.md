# Unit 24 — Assessment

## Knowledge quiz

Answer from the unit README and notebook. One correct option per question.

1. The core idea of a pretext task is to:
   - A) Use human labels more efficiently
   - B) Create a supervised signal from the data itself, so labels are not needed for pretraining
   - C) Make training slower but more accurate
   - D) Replace the need for any evaluation

2. In SimCLR, a "positive pair" is:
   - A) Two random images from the dataset
   - B) Two different augmented views of the same image
   - C) An image and its label
   - D) Two images of the same class

3. Why does InfoNCE benefit from more negatives?
   - A) It makes the loss smaller numerically
   - B) It turns the task into a finer-grained "pick your partner" classification, sharpening the features
   - C) It removes the need for augmentations
   - D) It reduces the batch size requirement

4. In SimCLR, the projection head is discarded after pretraining because:
   - A) It overfits the pretext task and the space before it keeps more general features
   - B) It is too large to store
   - C) It duplicates the encoder weights
   - D) It only works for rotations

5. MAE masks a very high fraction of input patches (around 75%) because:
   - A) It saves compute only
   - B) Images are spatially redundant, so low mask ratios make reconstruction trivial
   - C) Text requires the same ratio
   - D) Higher ratios increase batch size

6. MAE is the vision analogue of which NLP method?
   - A) GPT-style autoregressive next-token prediction
   - B) BERT-style masked token modeling
   - C) Word2Vec negative sampling
   - D) seq2seq machine translation

7. DINO trains a student to match a teacher, where the teacher is:
   - A) A separately labeled model
   - B) An exponential moving average of the student
   - C) The discriminator of a GAN
   - D) A larger supervised ViT

8. The linear probe evaluation measures:
   - A) Final task accuracy of the full network after fine-tuning
   - B) How linearly separable the frozen features are for the downstream task
   - C) The size of the encoder
   - D) The pretext task accuracy

9. In the lab, the random-encoder control exists to:
   - A) Provide the supervised upper bound
   - B) Verify that the SSL pretraining, not the architecture alone, is responsible for the probe gain
   - C) Reduce variance of the probe
   - D) Serve as the pretext baseline

10. Which is a classic SSL failure mode?
   - A) The encoder solving the pretext via low-level shortcuts that do not transfer downstream
   - B) The encoder training too fast
   - C) The probe being linear
   - D) Using too few unlabeled images for the pretext pool

## Practical tasks

1. **Second pretext.** Extend the notebook with a second pretext task — for example patch
   permutation (shuffle 2x2 patches, predict the permutation) — and report its pretext accuracy
   and linear-probe accuracy using the identical protocol.

2. **Probe comparison.** Add a kNN probe (scikit-learn `KNeighborsClassifier` on cached features)
   and report all four numbers: SSL linear, SSL kNN, random linear, random kNN. State in two
   sentences whether the kNN probe tracks the linear probe.

3. **Control discipline.** Retrain the supervised baseline with 3 seeds and report mean +/- std,
   then rewrite the notebook's comparison table so every row reports seeds, following the Unit 23
   log format.

## Answer key

1. B — Pretext tasks manufacture supervision from the raw data itself.
2. B — Two views of the same image form the positive pair that InfoNCE pulls together.
3. B — More negatives make the partner-selection task finer-grained, improving features.
4. A — The projection head specializes to the pretext loss; features before it transfer better.
5. B — Spatial redundancy means easy reconstruction unless most of the image is hidden.
6. B — MAE explicitly transplants BERT's masked modeling to images.
7. B — DINO's teacher is an EMA of the student; no labels are involved.
8. B — The linear probe measures linear separability of frozen features.
9. B — The control attributes the gain to the pretext task rather than the architecture.
10. A — Shortcut learning defeats transfer even when pretext accuracy is high.

## Grading rubric

| Component | Points | Notes |
|---|---|---|
| Knowledge quiz (10 questions) | 40 | 4 points per correct answer |
| Practical 1 — second pretext task | 15 | Same protocol; pretext + probe numbers reported |
| Practical 2 — kNN probe comparison | 15 | Four numbers reported; tracking discussed |
| Practical 3 — multi-seed baseline + table | 15 | 3 seeds, mean +/- std, log format respected |
| Code quality | 15 | Notebook reruns top to bottom; seeds fixed; guarded cells stay guarded |
| **Total** | **100** | **Pass at 70** |
