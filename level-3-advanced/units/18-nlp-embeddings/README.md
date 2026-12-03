# Unit 18 — NLP & Embeddings

**Level 3 · Unit 18 · Est. 12 h · Prerequisites: Unit 16**

## Overview

Before any transformer, text had to become numbers. This unit builds the
classical NLP pipeline end to end — cleaning, tokenization, vocabulary,
bag-of-words, TF-IDF, n-grams — and then jumps to the modern layer on top:
embeddings, vectors where distance means meaning. You will build a working
retrieval engine on an offline corpus, then (in guarded, Colab-friendly
cells) see sentence embeddings power true semantic search. This unit is the
on-ramp to Unit 19's transformers: tokenization and vocabulary choices made
here are exactly what those models consume.

## Learning objectives

By the end of this unit you can:

- Describe the text pipeline: cleaning, tokenization, vocabulary building,
  vectorization.
- Compute TF-IDF by hand and explain what problem it solves versus raw
  counts.
- Explain cosine similarity and why it suits sparse high-dimensional vectors.
- Use word n-grams and character n-grams for phrase capture and typo
  robustness.
- Explain word embeddings intuitively (distributional hypothesis; word2vec's
  skip-gram idea) without training one.
- Compute cosine similarity between sentence embeddings and build a mini
  semantic search engine.
- Identify embedding-space properties: analogy arithmetic, topic clustering.
- Argue when TF-IDF beats embeddings (tiny data, exact-term search, zero
  infrastructure) and when the reverse holds.

## Theory

**The text pipeline.** Raw text -> clean (lowercase, strip noise) ->
tokenize (split into units) -> build vocabulary (map tokens to indices) ->
vectorize (map documents to numeric vectors). Every decision here — case
folding, stemming, min token frequency — changes downstream results; this is
feature engineering for language.

**Bag of words.** A document becomes a vector of token counts over the
vocabulary; order is discarded ("not good" equals "good not"). Simple,
strong baseline, but raw counts over-weight frequent, uninformative words.

**TF-IDF, the math.** For term t in document d over N documents:

```text
tf(t, d)  = count(t in d) / length(d)
idf(t)    = log((1 + N) / (1 + df(t))) + 1        # smoothed, sklearn's formula
tfidf     = tf * idf,  L2-normalized per document
```

A term must be frequent *here* (tf) and rare *elsewhere* (idf) to score
highly. The smoothed idf avoids division by zero and dampens extremes.

**N-grams.** Unigrams ignore word order; bigrams restore short phrases
("not good"). Character n-grams (3-5) slice words into overlapping pieces,
giving morphological robustness (learn/learning/learned) and typo tolerance
("machne" still matches "machine") at vocabulary cost.

**Word embeddings, intuitively.** word2vec's insight (distributional
hypothesis): a word's meaning is its contexts, so train a tiny network to
predict a word from its neighbors (CBOW) or neighbors from the word
(skip-gram); the learned hidden weights *are* the vector. You do not train
one here — you consume pretrained ones. Similar meanings end up close;
famous linear structure emerges (king - man + woman ~= queen).

**Cosine similarity.** `cos(a,b) = a·b / (|a||b|)` measures angle, not
length — perfect when magnitude carries frequency rather than relevance, for
both sparse TF-IDF and dense embeddings. For L2-normalized vectors, cosine
is just a dot product.

**Sentence embeddings.** Word vectors average poorly for sentences
(polysemy, word order). Sentence encoders (e.g., Sentence-BERT-style
bi-encoders) produce one vector per sentence trained so that paraphrases
land close together. This powers semantic search: embed documents and
queries into the same space and rank by cosine.

**Semantic search.** The stack you build: corpus -> embed (once) -> query ->
embed -> top-k by cosine. Compare it with the TF-IDF retriever: word overlap
vs meaning overlap. Exact keyword search (legal citations, product codes)
still favors lexical methods; paraphrase and intent matching favors
embeddings.

**Embedding-space properties.** Clustering: same-topic sentences bunch up;
you can verify this with a printed similarity matrix. Analogies: vector
arithmetic captures relations in good models. Caveats: biases from training
data, and domain mismatch (a model trained on web text may misplace
medical jargon).

## Lab walkthrough

`18-nlp-embeddings.ipynb` is mostly offline; only the final section downloads a model
and is guarded:

1. **Corpus** — 24 sentences across four topics built in-cell (ML, cooking,
   sports, travel).
2. **BoW vs TF-IDF** — `CountVectorizer` and `TfidfVectorizer`, printed
   vocabulary samples, and a top-terms breakdown for one sentence showing
   tf, idf, and counts.
3. **Retrieval** — a `retrieve()` function with cosine similarity; four
   queries ranked against the corpus with scores.
4. **N-grams** — word (1,2)-grams vs char (3,5)-grams, then a deliberate
   typo query ("machne lerning") where word-level retrieval fails and
   character n-grams still succeed.
5. **Colab-friendly, guarded** — `sentence-transformers`
   (`all-MiniLM-L6-v2`, ~80 MB download): encode the corpus, print a
   similarity-matrix slice showing topic clustering, and run a mini
   semantic search over course-style snippets. Without internet it prints a
   skip message.

## Tools

- Python 3.10+, scikit-learn (vectorizers, cosine similarity), NumPy.
- Optional: `sentence-transformers` (internet, ~80 MB model) for the last
  cell; Colab has it preinstalled.
- No GPU needed anywhere in this unit.

## Video lessons

| Lesson | Channel | Link / how to find |
|---|---|---|
| CS224n: NLP with Deep Learning — full course page with lecture videos and notes | Stanford | https://web.stanford.edu/class/cs224n/ |
| Word2Vec clearly explained (fallback row) | StatQuest | Channel: StatQuest — search: "word2vec clearly explained" |

## Exercises

1. **TF-IDF by hand** — Recompute the lab's top-terms breakdown for one corpus sentence in pure NumPy using the smoothed idf formula from Theory, L2-normalizing the result. Assert your vector matches `TfidfVectorizer`'s output for the same document to ~1e-6, and explain any residual difference against sklearn's exact formula.
2. **Break the lexical retriever** — Extend the 24-sentence corpus with paraphrases (for example, a cooking sentence sharing no keywords with its query) and craft two queries: one where TF-IDF retrieval ranks the wrong topic first and one where it succeeds. Explain both outcomes via word overlap versus meaning overlap, then confirm the guarded `all-MiniLM-L6-v2` semantic search repairs the failure case.
3. **Char n-gram sweep** — On the lab's typo query "machne lerning", sweep character n-gram ranges (2-4, 3-5, 4-6) against the word-level baseline, recording which settings still retrieve the machine-learning sentences. Report the most typo-robust configuration that does not degrade the four clean queries, and justify the vocabulary-size trade-off.

Revisit [assessment.md](assessment.md) after attempting each exercise — its answer key shows the reasoning pattern expected.

## Project

**Semantic search engine** — author a ~50-sentence corpus, build both a
TF-IDF retriever and a sentence-embedding retriever, evaluate 10 queries
against both, and write a comparison arguing which to deploy — see
[`project/README.md`](project/README.md).

## Assessment

Ten multiple-choice questions plus three practical tasks, with an answer key
and a 100-point rubric (pass >= 70) — see
[`assessment.md`](assessment.md).

## Files in this unit

- [`README.md`](README.md) — this file
- [`18-nlp-embeddings.ipynb`](18-nlp-embeddings.ipynb) — text pipeline lab (offline core + guarded embeddings)
- [`assessment.md`](assessment.md) — quiz, practical tasks, answer key, rubric
- [`project/README.md`](project/README.md) — "Semantic search engine" project spec

## Further reading

- CS224n course page (lectures, notes, assignments):
  https://web.stanford.edu/class/cs224n/
- scikit-learn text feature extraction guide:
  https://scikit-learn.org/stable/
