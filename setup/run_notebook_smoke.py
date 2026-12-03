"""Execute the notebooks listed in .ci/notebook-smoke.txt as a CI smoke test.

Each notebook must be self-contained and fast (no network downloads,
no heavy training). Fails (exit 1) if any listed notebook raises.
"""

from __future__ import annotations

import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
LIST_FILE = ROOT / ".ci" / "notebook-smoke.txt"


def main() -> int:
    if not LIST_FILE.exists():
        print(f"Missing {LIST_FILE}; nothing to do.")
        return 0

    paths = [
        line.strip()
        for line in LIST_FILE.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.strip().startswith("#")
    ]
    if not paths:
        print("No notebooks listed in .ci/notebook-smoke.txt; nothing to do.")
        return 0

    failures: list[str] = []
    for relative_path in paths:
        notebook = ROOT / relative_path
        print(f"Executing {relative_path} ...", flush=True)
        if not notebook.exists():
            print(f"  FAILED: file not found: {relative_path}")
            failures.append(relative_path)
            continue
        result = subprocess.run(
            [
                sys.executable,
                "-m",
                "nbconvert",
                "--to",
                "notebook",
                "--execute",
                "--inplace",
                "--ExecutePreprocessor.timeout=300",
                str(notebook),
            ],
            check=False,
        )
        if result.returncode != 0:
            print(f"  FAILED: {relative_path}")
            failures.append(relative_path)

    if failures:
        print("Smoke test FAILED for: " + ", ".join(failures))
        return 1

    print("All smoke notebooks executed successfully.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
