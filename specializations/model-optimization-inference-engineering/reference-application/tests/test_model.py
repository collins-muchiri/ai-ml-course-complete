"""Model loading, validation and quantisation behaviour tests."""

from __future__ import annotations

import numpy as np
import pytest

from app.model import ModelBundle


def test_model_supports_fp32_and_int8(model_path):
    bundle = ModelBundle.load(model_path)
    features = np.zeros((5, bundle.feature_count), dtype=np.float32)
    fp32 = bundle.predict_proba(features, variant="fp32")
    int8 = bundle.predict_proba(features, variant="int8")
    assert fp32.shape == (5, 2)
    assert int8.shape == (5, 2)
    assert np.allclose(fp32.sum(axis=1), 1.0)
    assert np.allclose(int8.sum(axis=1), 1.0)
    assert np.isfinite(fp32).all()
    assert np.isfinite(int8).all()


def test_model_rejects_wrong_feature_count(model_path):
    bundle = ModelBundle.load(model_path)
    with pytest.raises(ValueError, match="12 features"):
        bundle.predict_proba([0.0, 1.0])


def test_model_rejects_non_finite_input(model_path):
    bundle = ModelBundle.load(model_path)
    with pytest.raises(ValueError, match="finite"):
        bundle.predict_proba([float("nan")] * bundle.feature_count)


def test_model_rejects_unknown_variant(model_path):
    bundle = ModelBundle.load(model_path)
    with pytest.raises(ValueError, match="variant"):
        bundle.predict_proba([0.0] * bundle.feature_count, variant="fp16")


def test_quantized_variant_is_reported(model_path):
    metadata = ModelBundle.load(model_path).metadata()
    assert metadata["variants"] == ["fp32", "int8"]
    assert metadata["quantization"] == "symmetric per-tensor weight-only INT8"
