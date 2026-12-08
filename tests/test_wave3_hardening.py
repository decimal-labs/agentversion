"""Regression tests for None provider/model diffs and bool quantization."""

from agentversion.diff import model_severity
from agentversion.hasher import _quantize_generation_config


def test_none_provider_filled_in_is_minor_not_major():
    severity, details = model_severity(
        {"provider": None, "model": "gpt-4o"},
        {"provider": "openai", "model": "gpt-4o"},
    )
    assert severity == "minor"
    assert any("provider" in d for d in details)


def test_none_model_filled_in_is_minor_not_major():
    severity, details = model_severity(
        {"provider": "openai", "model": None},
        {"provider": "openai", "model": "gpt-4o"},
    )
    assert severity == "minor"
    assert any("model" in d for d in details)


def test_bool_in_generation_config_is_not_quantized_to_float():
    out = _quantize_generation_config({"temperature": True, "top_p": 0.5})
    assert out["temperature"] is True
    assert type(out["temperature"]) is bool
    assert out["top_p"] == 0.5
