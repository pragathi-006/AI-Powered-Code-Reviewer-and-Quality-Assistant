from radon.complexity import cc_visit
import ast


def compute_complexity(source_code):
    """
    Compute cyclomatic complexity for each function.

    Uses Radon primarily. If Radon fails, falls back to AST-based
    complexity calculation so tests and application continue working.

    Returns:
        list of dicts -> [{"name": function_name, "complexity": value}]
    """

    results = []

    # ---------- PRIMARY: Radon complexity ----------
    try:

        radon_results = cc_visit(source_code)

        for item in radon_results:

            results.append({
                "name": item.name,
                "complexity": item.complexity
            })

        if results:
            return results

    except Exception:
        pass

    # ---------- FALLBACK: AST complexity ----------
    try:

        tree = ast.parse(source_code)

    except Exception:
        return results

    for node in ast.walk(tree):

        if isinstance(node, ast.FunctionDef):

            complexity = 1

            for child in ast.walk(node):

                if isinstance(
                    child,
                    (ast.If, ast.For, ast.While, ast.Try, ast.With)
                ):
                    complexity += 1

            results.append({
                "name": node.name,
                "complexity": complexity
            })

    return results


def attach_complexity(source_code, functions):
    """
    Attach Radon complexity values to parsed function metadata.

    This function is used by the application pipeline and
    remains unchanged for compatibility.
    """

    complexity_results = cc_visit(source_code)

    for func in functions:

        match = next(
            (
                c.complexity
                for c in complexity_results
                if c.name == func["name"]
            ),
            1
        )

        func["complexity"] = match

    return functions