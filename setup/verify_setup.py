"""Verify the course environment: Python version, core imports, optional DL stack.

Run:  python setup/verify_setup.py
Exit code 0 means Levels 1-2 are ready to go.
"""

from __future__ import annotations

import importlib
import sys

CORE = ["numpy", "pandas", "matplotlib", "seaborn", "sklearn", "statsmodels", "scipy", "jupyterlab"]
DL = [
    "torch",
    "torchvision",
    "transformers",
    "datasets",
    "accelerate",
    "peft",
    "mlflow",
    "xgboost",
    "lightgbm",
    "optuna",
]


def check(module_names: list[str]) -> bool:
    ok = True
    for name in module_names:
        try:
            module = importlib.import_module(name)
            version = getattr(module, "__version__", "unknown")
            print(f"  OK   {name:<14} {version}")
        except ImportError:
            ok = False
            print(f"  MISS {name:<14} (not installed)")
    return ok


def main() -> int:
    print(f"Python: {sys.version.split()[0]}")

    print("\nCore packages (required for Levels 1-2):")
    core_ok = check(CORE)

    print("\nDL & production packages (required from Unit 13 onward):")
    dl_ok = check(DL)

    print()
    if core_ok:
        print("Result: READY for Levels 1-2.")
    else:
        print("Result: INCOMPLETE. Run:  pip install -r requirements.txt")

    if not dl_ok and core_ok:
        print(
            "Note: DL stack missing - fine for now. Install with:  pip install -r requirements-dl.txt"
        )

    return 0 if core_ok else 1


if __name__ == "__main__":
    sys.exit(main())
