import ast
import os


NUMPY_HEADERS = {
    "Parameters",
    "Returns",
    "Raises",
    "Yields",
    "Attributes",
    "Examples",
    "Notes"
}


def detect_docstring_style(docstring: str):

    if ":param" in docstring:
        return "rest"

    if "Args:" in docstring:
        return "google"

    if "Parameters" in docstring and "----------" in docstring:
        return "numpy"

    return "plain"


def should_skip_line(line: str, style: str):

    stripped = line.strip()

    if not stripped:
        return True

    # -------------------------
    # reST style
    # -------------------------
    if style == "rest" and stripped.startswith(":"):
        return True

    # -------------------------
    # Google style
    # -------------------------
    if style == "google" and stripped.endswith(":"):
        return True

    # -------------------------
    # NumPy style
    # -------------------------
    if style == "numpy":

        # section headers
        if stripped in NUMPY_HEADERS:
            return True

        # dashed separator
        if set(stripped) == {"-"}:
            return True

        # parameter definitions
        if ":" in stripped:
            return True

        # exception names
        if stripped and stripped[0].isupper() and " " not in stripped:
            return True

        # parameter description lines
        if stripped and stripped[0].islower():
            return True

    return False


def validate_docstring(docstring, file, line_number, function_name):

    issues = []

    lines = [l.rstrip() for l in docstring.split("\n")]

    style = detect_docstring_style(docstring)

    # -------------------------
    # D400: Summary line rule
    # -------------------------
    summary = lines[0].strip()

    SECTION_HEADERS = (
        "Args:",
        "Arguments:",
        "Parameters",
        "Returns",
        "Raises",
        "Yields"
    )

    if summary.startswith(SECTION_HEADERS):

        issues.append(
            f"D401({line_number}): {file}:{line_number} "
            f"in public function {function_name} — "
            "Docstring is missing a summary line."
        )

    elif summary and not summary.endswith("."):

        issues.append(
            f"D400({line_number}): {file}:{line_number} "
            f"in public function {function_name} — "
            "Summary line must end with a period."
        )

    # -------------------------
    # D401: Descriptive lines
    # -------------------------
    # Skip descriptive validation for numpy style
    if style != "numpy":

        for i, line in enumerate(lines[1:], start=1):

            stripped = line.strip()

            if should_skip_line(stripped, style):
                continue

            if stripped and not stripped.endswith("."):

                issues.append(
                    f"D401({line_number + i}): {file}:{line_number+i} "
                    f"in public function {function_name} — "
                    "Descriptive docstring lines must end with a period."
                )

    return issues


def validate_pep257(code_or_path, file=None, scan_path=None):
    """
    Backward compatible validator.

    Supports:
    1️⃣ validate_pep257(code, file, scan_path)   ← used by your app
    2️⃣ validate_pep257("examples/sample_a.py")  ← used by tests
    """

    # -------- NEW: allow file path input --------
    if isinstance(code_or_path, str) and os.path.isfile(code_or_path):

        file_path = code_or_path

        with open(file_path, "r", encoding="utf-8") as f:
            code = f.read()

        file = os.path.basename(file_path)
        scan_path = os.path.dirname(file_path)

    else:
        code = code_or_path
    # --------------------------------------------

    issues = []

    try:
        tree = ast.parse(code)
    except Exception:
        return issues

    for node in ast.walk(tree):

        if isinstance(node, ast.FunctionDef):

            doc = ast.get_docstring(node)

            if not doc:

                issues.append(
                    f"D103({node.lineno}): {file}:{node.lineno} "
                    f"in public function {node.name} — Missing docstring."
                )

                continue

            issues.extend(
                validate_docstring(
                    doc,
                    file,
                    node.lineno,
                    node.name
                )
            )

    return issues