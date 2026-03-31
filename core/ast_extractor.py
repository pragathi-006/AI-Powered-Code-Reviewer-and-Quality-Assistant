import ast


def extract_structure(source_code):

    try:
        tree = ast.parse(source_code)
    except SyntaxError:
        return [], []

    functions = []
    classes = []

    for node in ast.walk(tree):

        if isinstance(node, ast.FunctionDef):

            doc = ast.get_docstring(node)
            functions.append({
                "name": node.name,
                "has_docstring": bool(doc),
                "start_line": node.lineno,
                "end_line": getattr(node, "end_lineno", node.lineno)
            })

        elif isinstance(node, ast.ClassDef):

            doc = ast.get_docstring(node)

            classes.append({
                "name": node.name,
                "lineno": node.lineno,
                "has_docstring": bool(doc)
            })

    return functions, classes