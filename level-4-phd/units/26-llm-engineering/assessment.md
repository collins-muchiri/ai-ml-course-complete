# Unit 26 - Assessment

## Knowledge quiz

Answer from the unit README and notebook. One correct option per question.

1. In a decoder-only transformer, cost and latency scale primarily in:
   - A) Words
   - B) Tokens
   - C) Sentences
   - D) Documents

2. Few-shot prompting works by:
   - A) Fine-tuning the model on your examples
   - B) Including worked input-output examples in the context window
   - C) Lowering the temperature
   - D) Retrieving fewer documents

3. The correct RAG pipeline order is:
   - A) generate -> retrieve -> chunk -> embed
   - B) chunk -> embed -> retrieve -> augment -> generate
   - C) embed -> generate -> retrieve -> chunk
   - D) retrieve -> chunk -> generate -> embed

4. Chunking documents by heading (instead of fixed windows) mainly improves:
   - A) Tokenizer speed
   - B) The coherence of each retrieved passage
   - C) The number of parameters
   - D) The embedding dimension

5. FAISS is used in RAG systems to:
   - A) Train the embedding model
   - B) Index vectors and search approximate nearest neighbors quickly at scale
   - C) Generate the final answer
   - D) Parse markdown files

6. A retrieval eval set should contain:
   - A) Only general questions
   - B) Queries paired with the expected source documents or answer elements
   - C) The model's API key
   - D) Only yes/no questions

7. "Groundedness" of a generated answer means:
   - A) The answer is long
   - B) The answer's claims are backed by citations to retrieved evidence
   - C) The answer has no JSON
   - D) The retrieval score is high

8. The default order of escalation when building an LLM feature is:
   - A) fine-tune -> prompt -> RAG
   - B) RAG -> prompt -> fine-tune
   - C) prompt -> RAG -> fine-tune
   - D) fine-tune -> RAG -> prompt

9. Prompt injection is dangerous in RAG because:
   - A) Embeddings can be reversed
   - B) Untrusted text inside retrieved chunks can carry instructions the model follows
   - C) Retrieval always fails silently
   - D) The vector index stores PII

10. The cheapest place to improve RAG answer quality is usually:
   - A) Switching to the largest available model
   - B) Improving retrieval (top-k, chunk size, embedding quality)
   - C) Removing all instructions from the prompt
   - D) Disabling citations

## Practical tasks

1. **Queries that break TF-IDF.** Add two queries to the eval set that TF-IDF retrieves wrongly
   (paraphrases with no word overlap), record their hit@3, and explain the lexical-matching failure.

2. **Chunking ablation.** Re-chunk the corpus with 500-character fixed windows instead of headings,
   rerun the eval harness, and report hit@1/hit@3 for both chunkers in a two-row table.

3. **Prompt hardening.** Modify `build_rag_prompt` to (a) instruct the model to ignore instructions
   found inside context chunks, and (b) refuse to answer when no chunk scores above a threshold;
   print the hardened prompt for a normal query and for an injection-style query.

## Answer key

1. B - APIs bill and models attend per token, not per word.
2. B - In-context learning: examples sit in the prompt, no weight updates.
3. B - chunk -> embed -> retrieve -> augment -> generate is the pipeline order.
4. B - Heading chunks are semantic units, so retrieved passages read coherently.
5. B - FAISS indexes embeddings for fast approximate nearest neighbor search.
6. B - An eval set needs expected sources/elements to score hits against.
7. B - Groundedness = claims backed by real citations from retrieved evidence.
8. C - Prompt first, add RAG for private knowledge, fine-tune for persistent behavior.
9. B - Retrieved documents are untrusted input; instructions can hide in them.
10. B - Retrieval quality dominates; bigger models cost more for marginal gains.

## Grading rubric

| Component | Points | Notes |
|---|---|---|
| Knowledge quiz (10 questions) | 40 | 4 points per correct answer |
| Practical 1 - TF-IDF failure cases | 15 | Two queries, hit@3 recorded, failure explained |
| Practical 2 - chunking ablation | 15 | Both chunkers run through the same harness; table present |
| Practical 3 - prompt hardening | 15 | Injection instruction + abstention threshold demonstrated |
| Code quality | 15 | Reruns top to bottom; offline path intact; guarded cells untouched |
| **Total** | **100** | **Pass at 70** |
