"""Quantisation quality-gate tests."""

from app.quantization import quantize_model
from app.training import train_model


def test_int8_experiment_preserves_quality_within_tolerance(tmp_path):
    model_path = tmp_path / "model.json"
    report_path = tmp_path / "quantization.json"
    train_model(model_path)
    report = quantize_model(model_path, report_path)
    assert report_path.exists()
    assert report["quantized"]["weight_bytes_int8"] * 4 == (
        report["baseline"]["weight_bytes_fp32"]
    )
    assert report["quality_delta"]["accuracy_drop"] <= 0.03
    assert report["quality_delta"]["mean_absolute_probability_error"] < 0.02
