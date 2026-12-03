# Unit 20 — Hugging Face Fine-tuning

**Level 3 · Unit 20 · Est. 12 h · Prerequisites: Unit 19**

## Overview

You built attention from scratch; now you use the ecosystem that turns it
into products. The Hugging Face stack — `transformers`, `datasets`,
tokenizers, `Trainer` — is how practitioners adapt pretrained models to
their tasks in hours instead of weeks. This unit fine-tunes
`distilbert-base-uncased` on a tiny SST-2 sentiment subset (300 examples, 1
epoch — CPU-feasible), always compared against an offline TF-IDF +
LogisticRegression baseline that runs even without internet. You will also
meet PEFT/LoRA, the technique that makes adaptation cheap.

## Learning objectives

By the end of this unit you can:

- Name the four ecosystem pieces (transformers, datasets, tokenizer, Trainer)
  and what each contributes.
- Tokenize text with an `AutoTokenizer` and inspect token ids, attention
  masks, and decoding round trips.
- Configure and run a `Trainer` fine-tuning loop with device auto-detection.
- Evaluate a classifier with accuracy and F1 via `compute_metrics`.
- Explain the PEFT/LoRA idea: frozen base model, low-rank trainable adapters
  injected into selected layers, and why that saves memory and checkpoints.
- Decide when to fine-tune versus prompt a larger model.
- Follow model-hub etiquette: metrics, license, intended use, and always
  publishing a classical baseline alongside.

## Theory

**The HF ecosystem.** `transformers` provides pretrained architectures and
the `Trainer` loop; `datasets` streams/downloads datasets with `load_dataset`
and maps tokenizers over them efficiently; the tokenizer is the contract
between text and model ids; `Trainer` bundles device handling, optimizer
defaults, checkpointing, logging, and evaluation so you configure rather
than write loop code.

**Tokenization in practice.** DistilBERT's WordPiece tokenizer splits text
into subword ids plus an attention mask (1 = real token, 0 = padding).
Subword tokenization means no out-of-vocabulary tokens: rare words decompose
into common pieces — the learned cousin of the character n-grams from Unit
18. Truncation/padding to `max_length` fixes tensor shapes for batching.

**Fine-tuning loop.** Load a checkpointed encoder with a fresh classification
head (`num_labels=2`), tokenize the data, then `Trainer(model, args,
train_dataset, eval_dataset, compute_metrics)` and `train()`. Defaults are
sane: AdamW, linear warmup schedule, gradient accumulation off, device
auto-detected. The learning-rate intuition from Unit 16 compresses to
"5e-5 for encoder fine-tuning".

**Metrics and evaluation.** Accuracy for balanced tasks; F1 (macro for
multi-class, binary for sentiment) when classes skew. Report on a held-out
slice the model never trained on, at minimum; ideally a proper test split.
The lab uses 300 train / 100 validation SST-2 examples — a teaching subset,
not a benchmark run.

**PEFT/LoRA.** Full fine-tuning updates every weight (DistilBERT: 66M
parameters). LoRA (Hu et al., 2021; paper in Further Reading) freezes the
base and trains small low-rank matrices BA added to selected weight paths
(attention projections), typically <1% of parameters: far less GPU memory,
tiny adapters (megabytes), one base model + many task adapters, and near
full-fine-tuning quality in most tasks. It is the default adaptation method
for larger models.

**Fine-tune vs prompt.** Prompt a large model first when the task is close
to its pretraining distribution, latency/cost is flexible, and data is
scarce. Fine-tune a small model when you need stable latency and cost,
consistent output format, or domain specialization — and when you must
version and audit the model. The baseline discipline stays the same either
way.

**Model hub etiquette.** Every upload carries: a model card (intended use,
data, metrics, limitations, bias), a license, and the baseline it must beat.
Public numbers on shared benchmarks; private data stays private. Capstone
III formalizes the model card.

## Lab walkthrough

`20-huggingface-finetuning.ipynb` has an offline half and a guarded online half:

1. **Offline (always runs):** an in-cell SST-2-style subset (300 examples,
   150 positive / 150 negative, deterministic) -> TF-IDF (1-2 grams) ->
   LogisticRegression; accuracy and F1 printed. This is the floor.
2. **Guarded (requires internet):** `load_dataset("glue", "sst2")`, select
   300 train + 100 validation examples, tokenizer demo with ids and a decode
   round trip. Skips with a clear message when offline.
3. **Guarded fine-tune:** distilbert-base-uncased, 1 epoch, batch 16, lr
   5e-5, `compute_metrics` with accuracy; device auto-detected; a few
   minutes on CPU, under a minute on a free Colab GPU.
4. **Guarded optional LoRA:** wrap DistilBERT with `LoraConfig` (r=8,
   targeting q_lin/v_lin) and print the trainable-parameter ratio.
5. **Summary cell:** baseline vs fine-tuned comparison, with honest notes
   that the two numbers are on different distributions and what the real
   SST-2 gap looks like.

## Tools

- Python 3.10+, scikit-learn (baseline), and for the online half:
  `transformers`, `datasets`, `torch`, optional `peft` —
  `setup/setup_env.sh --full` installs them, or use Colab.
- CPU works; free Colab GPU recommended for the fine-tune cell.

## Video lessons

| Lesson | Channel | Link / how to find |
|---|---|---|
| Hugging Face free course (NLP course with notebooks) | Hugging Face | https://huggingface.co/learn |
| Let's build GPT-2 (124M): what fine-tuning adapts | Andrej Karpathy | https://www.youtube.com/watch?v=l8pRSuU81PU |

## Exercises

1. **Tokenizer forensics** — In the guarded tokenizer cell, run encode/decode round trips on a contraction ("don't"), a misspelling ("beatuful"), a rare word, and a sentence longer than `max_length`. Print ids, tokens, and the attention mask, and explain how WordPiece handles each case, connecting the robustness to Unit 18's character n-grams.
2. **Fine-tune hyperparameter probe** — Re-run the guarded distilbert-base-uncased fine-tune on the 300-example SST-2 subset at learning rates {2e-5, 5e-5, 1e-4}, keeping 1 epoch and batch 16 fixed. Report accuracy and F1 for each next to the offline TF-IDF + LogisticRegression floor, and recommend a default learning rate in one sentence.
3. **LoRA budget explorer** — Extend the optional LoRA cell: sweep rank r in {4, 8, 16} and add the output projection alongside `q_lin`/`v_lin` as target modules, printing the trainable-parameter count and ratio for each configuration. State the memory-and-checkpoint trade-off for a 66M-parameter encoder, and when you would still choose full fine-tuning.

Revisit [assessment.md](assessment.md) after attempting each exercise — its answer key shows the reasoning pattern expected.

## Project

**Fine-tune and evaluate** — fine-tune a small model on a text
classification subset, produce an eval report that includes the TF-IDF
baseline, and document GPU/CPU runtime — see
[`project/README.md`](project/README.md).

## Assessment

Ten multiple-choice questions plus three practical tasks, with an answer key
and a 100-point rubric (pass >= 70) — see
[`assessment.md`](assessment.md).

## Files in this unit

- [`README.md`](README.md) — this file
- [`20-huggingface-finetuning.ipynb`](20-huggingface-finetuning.ipynb) — baseline + guarded fine-tune lab
- [`assessment.md`](assessment.md) — quiz, practical tasks, answer key, rubric
- [`project/README.md`](project/README.md) — "Fine-tune and evaluate" project spec

## Further reading

- LoRA paper (Hu et al., 2021): https://arxiv.org/abs/2106.09685
- Transformers documentation: https://huggingface.co/docs/transformers
- Datasets documentation: https://huggingface.co/docs/datasets
- Hugging Face free course: https://huggingface.co/learn
