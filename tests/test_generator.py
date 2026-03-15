# tests/test_generator.py
"""Tests for docstring generator."""

from core.docstring_generator import generate_docstring


def test_generate_google_docstring():
    """Test Google-style docstring generation."""

    fn = {
        "name": "add",
        "args": [
            {"name": "a", "annotation": "int"},
            {"name": "b", "annotation": "int"}
        ],
        "returns": "int"
    }

    doc = generate_docstring(fn, style="Google")

    assert isinstance(doc, str)
    assert "Args" in doc or "Parameters" in doc
    assert "Returns" in doc


def test_generate_numpy_docstring():
    """Test NumPy-style docstring generation."""

    fn = {
        "name": "calculate",
        "args": [{"name": "x", "annotation": "float"}],
        "returns": "float"
    }

    doc = generate_docstring(fn, style="NumPy")

    assert "Parameters" in doc
    assert "Returns" in doc
    assert "----------" in doc or "-------" in doc


def test_generate_rest_docstring():
    """Test reStructuredText-style docstring generation."""

    fn = {
        "name": "process",
        "args": [{"name": "data", "annotation": "str"}],
        "returns": "bool"
    }

    doc = generate_docstring(fn, style="reStructuredText")

    assert ":param" in doc or ":return" in doc


def test_invalid_style_raises_error():
    """Test invalid style handling."""

    fn = {"name": "test", "args": [], "returns": None}

    try:
        generate_docstring(fn, style="invalid_style")
        assert False
    except Exception as e:
        assert len(str(e)) > 0