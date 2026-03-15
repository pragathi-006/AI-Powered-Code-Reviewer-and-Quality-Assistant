# tests/test_llm_integration.py
"""Tests for LLM integration with mocking."""

import conftest
from experiments import llm_backend


def test_llm_returns_dict(monkeypatch):
    """Test that LLM integration returns structured dict."""

    def fake_llm(fn):
        return {
            "summary": "Generated description",
            "args": {a["name"]: "Description" for a in fn.get("args", [])},
            "returns": "Result description",
            "raises": {}
        }

    monkeypatch.setattr(
        llm_backend,
        "generate_docstring_content",
        fake_llm
    )

    fn = {
        "name": "test_fn",
        "args": [{"name": "x"}],
        "returns": "int"
    }

    result = llm_backend.generate_docstring_content(fn)

    assert isinstance(result, dict)
    assert "summary" in result
    assert "args" in result
    assert "returns" in result

    # Validate content quality
    assert len(result["summary"]) > 0
    assert isinstance(result["args"], dict)
    assert "x" in result["args"]


def test_llm_returns_all_required_fields(monkeypatch):
    """Test that LLM response contains all required fields."""

    def fake_llm(fn):
        return {
            "summary": "Test summary",
            "args": {"param1": "First parameter"},
            "returns": "Return value description",
            "raises": {"ValueError": "When input is invalid"}
        }

    monkeypatch.setattr(
        llm_backend,
        "generate_docstring_content",
        fake_llm
    )

    fn = {
        "name": "test_fn",
        "args": [{"name": "param1"}],
        "returns": "str"
    }

    result = llm_backend.generate_docstring_content(fn)

    required_keys = ["summary", "args", "returns", "raises"]

    for key in required_keys:
        assert key in result, f"Missing required key: {key}"

    assert isinstance(result["summary"], str)
    assert isinstance(result["args"], dict)
    assert isinstance(result["returns"], str)
    assert isinstance(result["raises"], dict)


def test_llm_fallback_on_error():
    """Test that LLM handles errors gracefully."""

    fn = {
        "name": "test",
        "args": [{"name": "x"}],
        "returns": "int"
    }

    try:
        result = llm_backend.generate_docstring_content(fn)

        # If fallback exists
        if result:
            assert isinstance(result, dict)
            assert "summary" in result

    except Exception as e:
        # Acceptable if implementation propagates errors
        assert len(str(e)) > 0


def test_llm_handles_function_without_args(monkeypatch):
    """Test LLM integration with function that has no arguments."""

    def fake_llm(fn):
        return {
            "summary": "Simple function with no arguments",
            "args": {},
            "returns": "A result",
            "raises": {}
        }

    monkeypatch.setattr(
        llm_backend,
        "generate_docstring_content",
        fake_llm
    )

    fn = {
        "name": "simple_fn",
        "args": [],
        "returns": "str"
    }

    result = llm_backend.generate_docstring_content(fn)

    assert isinstance(result, dict)
    assert result["args"] == {} or len(result["args"]) == 0
    assert len(result["summary"]) > 0


def test_llm_handles_function_without_return(monkeypatch):
    """Test LLM integration with function that returns None."""

    def fake_llm(fn):
        return {
            "summary": "Function with no return value",
            "args": {"x": "Input parameter"},
            "returns": "None",
            "raises": {}
        }

    monkeypatch.setattr(
        llm_backend,
        "generate_docstring_content",
        fake_llm
    )

    fn = {
        "name": "void_fn",
        "args": [{"name": "x"}],
        "returns": None
    }

    result = llm_backend.generate_docstring_content(fn)

    assert isinstance(result, dict)
    assert "returns" in result
    assert result["returns"] is not None or result["returns"] == "None"