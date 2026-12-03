#!/usr/bin/env bash
# One-command environment setup for the AI/ML course.
#
#   bash setup/setup_env.sh          # Levels 1-2 (core)
#   bash setup/setup_env.sh --full   # Levels 1-4 (adds PyTorch, transformers, MLOps tools)
#
set -euo pipefail

PYTHON_BIN="${PYTHON_BIN:-python3}"

if ! command -v "$PYTHON_BIN" >/dev/null 2>&1; then
    echo "ERROR: $PYTHON_BIN not found. Install Python 3.10+ or set PYTHON_BIN."
    exit 1
fi

echo "==> Creating virtual environment (.venv)"
"$PYTHON_BIN" -m venv .venv
# shellcheck disable=SC1091
source .venv/bin/activate

echo "==> Upgrading pip"
python -m pip install --upgrade pip

echo "==> Installing core requirements"
pip install -r requirements.txt

if [ "${1:-}" = "--full" ]; then
    echo "==> Installing deep-learning & production requirements (--full)"
    pip install -r requirements-dl.txt
else
    echo "==> Skipping DL/production stack. Re-run with --full when you reach Unit 13."
fi

echo "==> Registering Jupyter kernel"
python -m ipykernel install --user --name ai-ml-course --display-name "Python 3 (ai-ml-course)"

echo "==> Verifying setup"
python setup/verify_setup.py

echo ""
echo "Setup complete. To activate later:  source .venv/bin/activate"
echo "To start learning:                  jupyter lab"
