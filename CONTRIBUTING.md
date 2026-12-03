# Contributing to AI/ML Course Complete

Thank you for improving this free course. Contributions of every size are welcome.

## How to contribute

1. Fork the repository and create a branch from `main`.
2. Make your change (see the scope list below).
3. Run the checks locally:
   ```bash
   pip install ruff
   ruff check .
   python setup/run_notebook_smoke.py   # only needed if you touched a smoke-listed notebook
   ```
4. Open a pull request describing what changed and why.

## What to contribute

- **Broken links** - the highest-value fix. If a dataset or video link is dead, open a PR replacing it with a working free alternative.
- **Clarified explanations** - anything that confused you in a unit README, notebook, or assessment.
- **Better exercises** - new quiz questions, harder practical tasks, improved notebook cells.
- **New units** - open an issue first with the proposed unit outline so we can agree on scope and placement.

## Style rules

- Markdown files: plain GitHub Markdown, sentence-per-line is fine, no HTML.
- Python (in notebooks and scripts): pass `ruff check`. Prefer clear names over clever code.
- Notebooks must run top to bottom. Any notebook added to `.ci/notebook-smoke.txt` must be self-contained, fast (< 2 minutes), and require no network access.
- Never commit datasets or model binaries (see `.gitignore`). Link to free sources instead.
- Only free and open resources: no paid courses, no API-key-required tools, no fabricated URLs. If you are not sure a URL works, write a search phrase instead (e.g., *Channel: StatQuest - search: "ROC and AUC"*).

## Licensing

By contributing you agree your contributions are licensed under the repository's MIT License.
