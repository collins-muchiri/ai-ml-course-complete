"""Train and export the deterministic demonstration model."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from app.training import train_model


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("app/artifacts/model.json"),
        help="Output path for the portable JSON model artifact",
    )
    args = parser.parse_args()
    artifact = train_model(args.output)
    print(
        json.dumps(
            {
                "output": str(args.output),
                "model_name": artifact["model_name"],
                "model_version": artifact["model_version"],
                "training_metrics": artifact["training_metrics"],
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
