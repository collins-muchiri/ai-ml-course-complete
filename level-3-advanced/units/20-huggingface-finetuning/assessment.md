# Unit 20 — Assessment

## Knowledge quiz

1. In the HF ecosystem, `Trainer` mainly provides:
   - A) Tokenization algorithms
   - B) A configured training loop with device handling and checkpointing
   - C) Dataset storage
   - D) The model architecture

2. An attention mask of all ones for a sequence without padding means:
   - A) Every token is attended to
   - B) No token is attended to
   - C) The model is frozen
   - D) The input is truncated

3. DistilBERT's tokenizer splits unknown words into:
   - A) Characters only
   - B) Whole-word fallback to [UNK] always
   - C) Common subword pieces
   - D) Random n-grams

4. A typical fine-tuning learning rate for encoder models is:
   - A) 5e-1
   - B) 5e-3
   - C) 5e-5
   - D) 5e-8

5. LoRA trains:
   - A) All parameters
   - B) Small low-rank matrices added to selected layers, base frozen
   - C) Only the tokenizer
   - D) Only the attention mask

6. `compute_metrics` in Trainer receives:
   - A) The raw dataset
   - B) An EvalPrediction of logits and gold labels, returns a metric dict
   - C) The optimizer state
   - D) The tokenizer

7. The main reason to keep a TF-IDF baseline when fine-tuning is:
   - A) TF-IDF is more accurate
   - B) It defines the floor a neural model must beat to justify its cost
   - C) It replaces evaluation
   - D) Trainer requires it

8. Fine-tuning is usually preferred over prompting when:
   - A) Zero data is available
   - B) You need stable latency, cost control, and a versioned specialist
   - C) The task is exactly the pretrained distribution
   - D) You want zero training steps

9. A model card should document:
   - A) Only the license
   - B) Intended use, data, metrics, limitations, and bias
   - C) Only the download count
   - D) Only the architecture size

10. `load_dataset("glue", "sst2")` returns:
    - A) A pandas DataFrame
    - B) A DatasetDict with train/validation/test splits of arrow tables
    - C) A list of Python strings
    - D) A numpy array

## Practical tasks

1. **Tokenizer forensics.** Tokenize these three strings with the DistilBERT
   tokenizer (Colab or local): "unbelievable", "unbelievably good", and a
   misspelling "unbeleivable". Print ids and decoded text for each; write
   3-5 sentences on how WordPiece handled them and what that means for typos
   in production data.

2. **Baseline discipline.** Run the lab's TF-IDF baseline with
   `ngram_range=(1,1)` vs `(1,2)` and report both accuracy/F1 values. In 3-5
   sentences, explain the difference and what it implies about bigrams in
   sentiment.

3. **Tiny fine-tune variant.** Rerun the guarded fine-tune cell with 150
   examples instead of 300 (Colab is fine). Report eval accuracy for 150 vs
   300 and write one sentence on data-efficiency: is doubling the data worth
   it at this scale?

## Answer key

1. B — Trainer wraps the loop, device placement, checkpointing, and logging.
2. A — ones mark real tokens; attention is allowed everywhere in the sequence.
3. C — WordPiece decomposes unknown words into known subword units.
4. C — 5e-5 is the standard encoder fine-tuning rate.
5. B — LoRA freezes the base and trains rank-r adapter matrices.
6. B — EvalPrediction (logits, labels) in, metrics dict out.
7. B — a neural model that cannot beat the cheap baseline is not justified.
8. B — production constraints (latency, cost, versioning) drive fine-tuning.
9. B — those five sections are the minimum honest model card.
10. B — datasets returns arrow-backed DatasetDict splits.

## Grading rubric

| Component | Points | What earns full credit |
|---|---|---|
| Knowledge quiz (10 x 4) | 40 | 8+ correct |
| Practical 1: tokenizer forensics | 15 | Ids/decodes shown, correct WordPiece analysis |
| Practical 2: baseline discipline | 15 | Both ngram configs run and interpreted |
| Practical 3: tiny fine-tune variant | 15 | Both runs reported; data-efficiency statement |
| Code quality | 15 | Seeded, guarded cells untouched, clean prints |
| **Total** | **100** | **Pass >= 70** |
