def calculate_metrics(functions, classes, file_name, mi):

    total_functions = len(functions)
    documented = sum(1 for f in functions if f["has_docstring"])
    coverage = (documented / total_functions) * 100 if total_functions else 0
    total_complexity = sum(f["complexity"] for f in functions)

    return {
        "file_name": file_name,
        "total_functions": total_functions,
        "total_classes": len(classes),
        "total_complexity": total_complexity,
        "coverage_percent": round(coverage, 2),
        "maintainability_index": mi
    }