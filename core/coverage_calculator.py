def calculate_metrics(
    functions,
    classes=None,
    file_name=None,
    maintainability_index=None,
    threshold=None
):
    """
    Calculates documentation coverage and complexity metrics.

    Backward compatible:
    - Works with original app calls
    - Works with test suite calls
    """

    # -------- DEFAULTS FOR TEST COMPATIBILITY --------
    if classes is None:
        classes = []

    if file_name is None:
        file_name = "unknown"

    if maintainability_index is None:
        maintainability_index = 0
    # -------------------------------------------------

    total_functions = len(functions)
    total_classes = len(classes)

    total_complexity = sum(
        f.get("complexity", 0) for f in functions
    )

    functions_with_doc = sum(
        1 for f in functions if f.get("has_docstring")
    )

    functions_without_doc = total_functions - functions_with_doc

    coverage = (
        (functions_with_doc / total_functions) * 100
        if total_functions > 0 else 0
    )

    report = {
        "file_name": file_name,
        "total_functions": total_functions,
        "total_classes": total_classes,
        "total_complexity": total_complexity,
        "functions_with_doc": functions_with_doc,
        "functions_without_doc": functions_without_doc,
        "coverage_percent": round(coverage, 2),
        "maintainability_index": maintainability_index
    }

    # -------- ADD AGGREGATE SECTION FOR TESTS --------
    aggregate = {
        "total_functions": total_functions,
        "documented": functions_with_doc,
        "coverage_percent": round(coverage, 2)
    }

    if threshold is not None:
        aggregate["meets_threshold"] = coverage >= threshold

    report["aggregate"] = aggregate
    # -------------------------------------------------

    return report