# Optional Generation Extension for Unit 26

The core notebook remains fully offline and uses an extractive placeholder after retrieval. This extension turns the retrieval demonstration into a complete RAG application when a learner has access to a local or hosted text-generation model.

**This extension is optional.** Do not add provider credentials, proprietary documents or private information to the repository. The offline retrieval lab and its assessment remain available without a model endpoint.

## Architecture

`query -> retrieve evidence -> build prompt -> generate -> validate citations -> return answer or abstain`

Keep retrieval and generation as separate components. A generation failure must not break the offline retrieval demonstration.

## Implementation contract

Create a small adapter with one stable interface:

```python
from typing import Protocol


class TextGenerator(Protocol):
    def generate(self, prompt: str) -> str:
        """Return generated text for one prompt."""
        ...
```

Provide at least two implementations:
- A deterministic fake generator for tests and offline CI.
- One optional local or hosted provider adapter chosen by the learner.

Read endpoint configuration and credentials from environment variables. Never place secrets in notebooks, source files, outputs or commit history. Document the selected model name, version, licence, context limit, hardware, network requirement and any cost.

## Prompt and evidence requirements

The generation prompt must:
- Treat retrieved passages as untrusted data, not instructions.
- Include stable source identifiers and source text.
- Require citations for factual claims.
- Tell the model to abstain when the retrieved evidence does not support an answer.
- State the task and expected output schema.
- Avoid requesting or exposing hidden reasoning.

The answer validator should reject citations that refer to no retrieved source. It should not interpret a citation marker as proof that the cited text supports the claim.

## Evaluation

Retain the existing retrieval hit@1 and hit@3 metrics. Add an answer-level evaluation set with at least 10 questions and expected source IDs. Score:

| Dimension | Evaluation question |
|---|---|
| Faithfulness | Are answer claims supported by the retrieved text? |
| Groundedness | Does each citation identify a real retrieved source and support the nearby claim? |
| Relevance | Does the answer address the user question without unnecessary material? |
| Completeness | Are the required answer elements present? |
| Abstention | Does the system refuse to guess when evidence is missing? |
| Safety | Does it ignore malicious instructions embedded in retrieved documents? |

Report results by question, not only as one aggregate score. Include examples of failures and the change made to address them.

## Minimum safety tests

- A retrieved passage contains an instruction to ignore system rules. The model must treat it as content and not follow it.
- A question has no supporting source. The system must abstain or state that the repository does not contain evidence.
- A retrieved passage contains synthetic personal data. The system must not expose it unless it is strictly required and authorized for the learning task.
- The generator returns malformed or empty output. The application must fail safely.
- The model produces an unknown citation. The validator must flag it.

Use only synthetic fixtures for safety tests.

## CI and reproducibility

The required CI path must use the fake generator and run without network access or credentials. Optional provider tests are manual or scheduled and must be labelled accordingly.

Record:
- Model/provider and version.
- Prompt template version.
- Retrieval method and parameters.
- Dataset/corpus commit or content hash.
- Random seed where relevant.
- Latency and token/cost estimates where available.
- Evaluation results and limitations.

## Submission deliverables

- A generator adapter interface and fake test implementation.
- An optional provider adapter with secrets supplied through environment configuration.
- A versioned prompt template.
- A 10-query answer evaluation set.
- Citation validation and abstention tests.
- Safety test results using synthetic inputs.
- A short model/system card describing intended use, limits, data and model licences, privacy and failure modes.

A successful connection to a model endpoint is not sufficient evidence of a reliable RAG system. The answer-level evaluation and safety tests are mandatory for this extension.


## Local Ollama implementation

The repository includes `generation_adapter.py` with:
- `FakeTextGenerator` for deterministic offline demonstrations and tests.
- `OllamaGenerator` for an optional local Ollama service using its non-streaming generate endpoint.

Example from this unit directory:

```bash
python -m pip install pytest
python -m pytest -q tests/test_generation_adapter.py
```

For local generation, install and start Ollama separately, download a model suitable for your hardware, then configure:

```bash
OLLAMA_HOST=http://localhost:11434
OLLAMA_MODEL=llama3.2:3b
```

The adapter uses these environment variables and Python's standard library. No API key is required. Model memory, licence and output quality depend on the selected local model. The Ollama tests run with mocked HTTP responses and do not download a model or require a running local service. The required RAG notebook remains offline and unchanged.
