# tests/test_coverage_reporter.py

from core.coverage_calculator import calculate_metrics
from core.docstring_extractor import extract_functions_with_docstrings


def test_coverage_keys_exist():

    functions = extract_functions_with_docstrings("examples")

    report = calculate_metrics(functions)

    assert "aggregate" in report
    assert "coverage_percent" in report["aggregate"]
    assert "total_functions" in report["aggregate"]
    assert "documented" in report["aggregate"]


def test_coverage_threshold_check():

    functions = extract_functions_with_docstrings("examples")

    report = calculate_metrics(functions, threshold=90)

    assert "meets_threshold" in report["aggregate"]
    assert isinstance(report["aggregate"]["meets_threshold"], bool)


def test_empty_input_handling():

    report = calculate_metrics([])

    assert report["aggregate"]["total_functions"] == 0
    assert report["aggregate"]["coverage_percent"] == 0