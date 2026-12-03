# Unit 18 — Assessment

## Knowledge quiz

1. Bag of words discards:
   - A) Word frequency
   - B) Vocabulary size
   - C) Word order and structure
   - D) Punctuation only

2. IDF of a term appearing in every document is (smoothed sklearn formula):
   - A) Very large
   - B) Zero
   - C) 1
   - D) Negative infinity

3. TF-IDF boosts a term when it is:
   - A) Frequent in the corpus and absent in the document
   - B) Frequent in this document and rare across the corpus
   - C) Short and uppercase
   - D) A stopword

4. Cosine similarity of two identical non-zero vectors is:
   - A) 0
   - B) 0.5
   - C) 1
   - D) Undefined

5. Character n-grams (3-5) mainly provide:
   - A) Faster training
   - B) Lower memory
   - C) Robustness to typos and morphology
   - D) Perfect disambiguation of antonyms

6. The distributional hypothesis behind word2vec says:
   - A) Language evolves predictably
   - B) Words with similar contexts have similar meanings
   - C) Documents share global topics
   - D) Embeddings must be 300-dimensional

7. For two L2-normalized vectors, cosine similarity equals:
   - A) Euclidean distance
   - B) The dot product
   - C) Manhattan distance
   - D) Jaccard similarity

8. A bigram vocabulary mainly helps capture:
   - A) Typos
   - B) Short phrases and negations like "not good"
   - C) Character-level noise
   - D) Synonyms

9. Semantic search differs from TF-IDF retrieval primarily because it matches:
   - A) Exact keywords
   - B) Meaning, even with zero word overlap
   - C) Document length
   - D) Publication dates

10. A good reason to still ship TF-IDF retrieval is:
    - A) It understands paraphrases
    - B) It is cheap, exact-term-friendly, and needs no model hosting
    - C) It clusters topics automatically
    - D) It handles multilingual text natively

## Practical tasks

1. **Hand-compute TF-IDF.** For a 3-document corpus where "network" appears
   twice in document 1 (length 10), zero times in documents 2-3, compute the
   smoothed idf and the tf-idf weight in document 1. Show all steps.

2. **Retriever stress test.** Add five sentences to the lab's corpus that
   intentionally share vocabulary with two topics (e.g., "The coach
   substituted the tired model after sixty epochs of training"). Run three
   queries and report where TF-IDF retrieval mis-ranks and why.

3. **Embedding sanity check.** Using the guarded sentence-embedding cell (or
   its output run in Colab), print the similarity matrix of six sentences
   from two topics and identify the two most similar cross-topic pairs.
   Comment on whether the embedding "knows" the topics.

## Answer key

1. C — BoW keeps counts but throws away order and syntax.
2. B — df = N makes the log ratio 1, so idf = log(1) = 0.
3. B — the classic tf * idf criterion for informative terms.
4. C — angle 0 gives cosine 1 regardless of magnitude.
5. C — sub-word pieces survive misspellings and inflections.
6. B — meaning is inferred from the company a word keeps.
7. B — normalizing to unit length makes dot product equal cosine.
8. B — bigrams restore minimal word-order information.
9. B — embeddings place paraphrases nearby despite no shared tokens.
10. B — lexical retrieval is cheap, auditable, and great for exact terms.

## Grading rubric

| Component | Points | What earns full credit |
|---|---|---|
| Knowledge quiz (10 x 4) | 40 | 8+ correct |
| Practical 1: hand-computed TF-IDF | 15 | Correct smoothed idf and weight with steps |
| Practical 2: retriever stress test | 15 | New sentences added; mis-ranks found and explained |
| Practical 3: embedding sanity check | 15 | Matrix printed; cross-topic pairs identified and discussed |
| Code quality | 15 | Seeded, reused lab helpers, clean function structure |
| **Total** | **100** | **Pass >= 70** |
