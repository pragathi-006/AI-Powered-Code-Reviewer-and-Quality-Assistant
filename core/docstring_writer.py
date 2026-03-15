import ast
import os


def apply_docstring(source_or_path, function_name, docstring):

    # ------------------------------
    # Detect if input is path or code
    # ------------------------------
    if os.path.exists(source_or_path):
        file_mode = True
        file_path = source_or_path

        with open(file_path, "r", encoding="utf-8") as f:
            source = f.read()

    else:
        file_mode = False
        source = source_or_path

    tree = ast.parse(source)

    modified = False

    for node in ast.walk(tree):

        if isinstance(node, ast.FunctionDef) and node.name == function_name:

            # Replace existing docstring
            if (
                node.body
                and isinstance(node.body[0], ast.Expr)
                and isinstance(node.body[0].value, ast.Constant)
                and isinstance(node.body[0].value.value, str)
            ):

                if node.body[0].value.value != docstring:
                    node.body[0].value.value = docstring
                    modified = True

            else:

                node.body.insert(
                    0,
                    ast.Expr(value=ast.Constant(value=docstring))
                )
                modified = True

    updated_code = ast.unparse(tree)

    # ------------------------------
    # Write file only in file mode
    # ------------------------------
    if file_mode and modified:

        with open(file_path, "w", encoding="utf-8") as f:
            f.write(updated_code)

    return updated_code