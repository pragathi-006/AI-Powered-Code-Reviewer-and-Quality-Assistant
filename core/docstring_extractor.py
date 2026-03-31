import ast
import os


def extract_functions_with_docstrings(path):
    """
    Extract functions and their docstrings.

    Supports:
    1) Single file input (used by application)
    2) Folder input (used by test suite)
    """

    # -------- CASE 1: DIRECTORY INPUT (for tests) --------
    if os.path.isdir(path):

        results = []

        for file in os.listdir(path):

            if not file.endswith(".py"):
                continue

            file_path = os.path.join(path, file)

            with open(file_path, "r", encoding="utf-8") as f:
                source = f.read()

            tree = ast.parse(source)

            file_functions = []

            for node in ast.walk(tree):

                if isinstance(node, ast.FunctionDef):

                    args = [
                        {"name": arg.arg}
                        for arg in node.args.args
                    ]

                    docstring = ast.get_docstring(node)

                    file_functions.append({
                        "name": node.name,
                        "args": args,
                        "has_docstring": bool(docstring),
                        "start_line": node.lineno,
                        "end_line": getattr(node, "end_lineno", node.lineno)
                    })

            results.append({
                "file_path": file_path,
                "functions": file_functions
            })

        return results

    # -------- CASE 2: SINGLE FILE INPUT (original behavior) --------
    with open(path, "r", encoding="utf-8") as f:
        source = f.read()

    tree = ast.parse(source)
    lines = source.splitlines()

    functions = []

    for node in ast.walk(tree):

        if isinstance(node, ast.FunctionDef):

            start = node.lineno - 1
            end = node.end_lineno

            function_code = "\n".join(lines[start:end])

            docstring = ast.get_docstring(node)

            functions.append({
                "name": node.name,
                "docstring": docstring,
                "has_docstring":bool(docstring),
                "code": function_code,
                "start_line": node.lineno,
                "end_line":  getattr(node, "end_lineno", node.lineno)
            })

    return functions