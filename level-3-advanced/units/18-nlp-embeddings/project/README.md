# Unit 18 Project — Semantic search engine

## Goal

Build and evaluate **two** retrieval systems over a corpus you author — a
TF-IDF retriever and a sentence-embedding retriever — on 10 realistic
queries, and write a comparison that takes a deployment stance. This is the
project where "retrieval quality" stops being a vibe and becomes a table.

## Dataset

A corpus of **~50 sentences you author yourself** (not copied), on 3-5
coherent topics of your choice (course help, cooking, sports, travel,
hobby...). Requirements:

- Sentences 10-25 words each, written in one file (`corpus.txt`, one per
  line).
- Include at least 5 paraphrase pairs (same meaning, different words, e.g.,
  "How do I deploy a model" / "Steps to put my classifier online") and at
  least 5 cross-topic vocabulary collisions (shared words, different
  meanings).
- 10 queries in `queries.txt`, each with the line number(s) of the sentence(s)
  a perfect retriever would return first (`queries_gold.txt`).

## Requirements

- [ ] Author the corpus and queries with gold labels (above format).
- [ ] TF-IDF retriever: sklearn `TfidfVectorizer` (try `ngram_range=(1,2)`
      and a char n-gram variant), cosine similarity, top-3 per query.
- [ ] Embedding retriever: `sentence-transformers` (e.g.,
      `all-MiniLM-L6-v2`), L2-normalized embeddings, cosine top-3 per query.
      Run in Colab if you have no local internet/GPU; paste results in.
- [ ] Evaluation metric: hit@1 and hit@3 (gold sentence ranked first / in
      top-3) for each system across all 10 queries — a 2x2 results table.
- [ ] Analyze at least 3 concrete query failures per system (quote the
      query, the returned sentence, the score).
- [ ] Keep a seeded, runnable `evaluate.py` that regenerates the table.
- [ ] Write the comparison (Deliverables) with a deployment recommendation.

## Deliverables

1. `corpus.txt`, `queries.txt`, `queries_gold.txt` — data files.
2. `retrieve_tfidf.py` and `retrieve_embeddings.py` — the two retrievers.
3. `evaluate.py` — runs both, prints the hit@1/hit@3 table.
4. `REPORT.md` — results table, failure analyses, and a final
   recommendation: which system would you deploy, for which query mix, and
   what would make you switch (latency, infrastructure, multilingual needs).

## Rubric

| Criterion | Points |
|---|---|
| Corpus quality: ~50 sentences, paraphrases, collisions, gold labels | 20 |
| TF-IDF retriever correct (transform, not refit, on queries) | 15 |
| Embedding retriever correct (normalized, same space) | 15 |
| Evaluation: hit@1/hit@3 table over 10 queries, reproducible | 20 |
| Failure analysis: 3+ concrete, quoted, explained | 15 |
| REPORT.md: deployment recommendation with trade-offs | 10 |
| Code quality: seeded, runnable end to end | 5 |
| **Total** | **100** |
