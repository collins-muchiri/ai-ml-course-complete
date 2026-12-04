"""Validate the AI/ML course's unit structure, assessment files and notebooks.

This is a static validation gate. It does not claim that every notebook executes.
"""

from __future__ import annotations

import ast
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LEVELS = {
    "level-1-beginner": 8,
    "level-2-intermediate": 6,
    "level-3-advanced": 8,
    "level-4-phd": 5,
}
errors: list[str] = []
checks = 0


def require(condition: bool, message: str) -> None:
    global checks
    checks += 1
    if not condition:
        errors.append(message)


for level, expected_count in LEVELS.items():
    unit_root = ROOT / level / "units"
    units = sorted(p for p in unit_root.iterdir() if p.is_dir()) if unit_root.exists() else []
    require(
        len(units) == expected_count,
        f"{level}: expected {expected_count} unit directories, found {len(units)}",
    )
    for unit in units:
        for relative in ("README.md", "notebook.ipynb", "assessment.md", "project/README.md"):
            require((unit / relative).is_file(), f"{unit.relative_to(ROOT)} missing {relative}")
        notebook = unit / "notebook.ipynb"
        if notebook.is_file():
            try:
                data = json.loads(notebook.read_text(encoding="utf-8"))
                require(
                    data.get("nbformat") == 4, f"{notebook.relative_to(ROOT)}: expected nbformat 4"
                )
                require(
                    isinstance(data.get("cells"), list) and bool(data["cells"]),
                    f"{notebook.relative_to(ROOT)}: missing cells",
                )
                for index, cell in enumerate(data.get("cells", [])):
                    require(
                        cell.get("cell_type") in {"markdown", "code", "raw"},
                        f"{notebook.relative_to(ROOT)}: invalid cell type at {index}",
                    )
                    require(
                        isinstance(cell.get("source"), (str, list)),
                        f"{notebook.relative_to(ROOT)}: invalid source at cell {index}",
                    )
            except (OSError, json.JSONDecodeError) as exc:
                errors.append(f"{notebook.relative_to(ROOT)}: invalid JSON ({exc})")

for source in sorted(ROOT.rglob("*.py")):
    if any(part in {".venv", "__pycache__", ".git"} for part in source.parts):
        continue
    try:
        ast.parse(source.read_text(encoding="utf-8"), filename=str(source))
        checks += 1
    except (OSError, SyntaxError) as exc:
        errors.append(f"{source.relative_to(ROOT)}: Python syntax error ({exc})")

notebook_count = sum(1 for p in ROOT.rglob("*.ipynb") if ".git" not in p.parts)
print(f"Static curriculum validation: {checks} checks; {notebook_count} notebooks discovered.")
if errors:
    print(f"FAILED: {len(errors)} issue(s)")
    for error in errors:
        print(f" - {error}")
    sys.exit(1)
print(
    "PASSED: unit guides, assessment/project entry points, notebook structures and Python syntax."
)
print(
    "NOTE: notebook execution is limited to the explicit smoke-test list in .ci/notebook-smoke.txt."
)
