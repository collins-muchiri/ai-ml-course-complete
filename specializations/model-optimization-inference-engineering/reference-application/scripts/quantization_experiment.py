"""Create and evaluate a symmetric per-tensor INT8 weight representation."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from app.quantization import quantize_model


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", type=Path, default=Path("app/artifacts/model.json"))
    parser.add_argument("--report", type=Path, default=Path("reports/quantization_report.json"))
    parser.add_argument(
        "--max-accuracy-drop",
        type=float,
        default=0.03,
        help="Fail when the absolute accuracy drop exceeds this tolerance",
    )
    args = parser.parse_args()
    if args.max_accuracy_drop < 0:
        parser.error("--max-accuracy-drop must be non-negative")

    report = quantize_model(args.model, args.report)
    print(json.dumps(report, indent=2))
    accuracy_drop = report["quality_delta"]["accuracy_drop"]
    if accuracy_drop > args.max_accuracy_drop:
        raise SystemExit(
            f"Quality gate failed: accuracy drop {accuracy_drop:.4f} exceeds "
            f"{args.max_accuracy_drop:.4f}"
        )


if __name__ == "__main__":
    main()
