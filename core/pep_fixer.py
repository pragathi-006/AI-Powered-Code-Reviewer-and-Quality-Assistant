import re
import ast
from experiments.llm_backend import build_llm

_llm_instance = None


# ==========================================
# LLM LOADER
# ==========================================
def get_llm():
    global _llm_instance
    if _llm_instance is None:
        _llm_instance = build_llm()
    return _llm_instance


# ==========================================
# CLEAN LLM OUTPUT
# ==========================================
def clean_llm_output(code: str) -> str:
    """
    Extract only valid Python code from LLM output.
    Removes markdown fences and trims explanation.
    """

    code = re.sub(r"```[a-zA-Z]*", "", code)
    code = code.replace("```", "")
    code = code.strip()

    lines = code.splitlines()

    for start in range(len(lines)):
        for end in range(len(lines), start, -1):
            candidate = "\n".join(lines[start:end]).strip()
            try:
                ast.parse(candidate)
                return candidate
            except:
                continue

    return code


# ==========================================
# ENSURE MODULE DOCSTRING
# ==========================================
def ensure_module_docstring(code: str):

    try:
        tree = ast.parse(code)
        if ast.get_docstring(tree):
            return code
    except Exception:
        return code

    module_doc = '"""This module provides documented functions."""\n\n'

    return module_doc + code


# ==========================================
# GENERATE SUMMARY FROM FUNCTION NAME
# ==========================================
def generate_summary_from_function(func_name):

    name = func_name.replace("_", " ")
    name = name.capitalize()

    return f"{name} function."


# ==========================================
# AUTO FIX ALL (LLM FULL REWRITE)
# ==========================================
def generate_pep257_fixed_code(source_code: str):

    llm = get_llm()

    prompt = f"""
Rewrite the following Python file so that:

1. Every function has a docstring.
2. Summary lines end with a period.
3. Add summary line if missing.
4. Do NOT change logic.
5. Return ONLY valid Python code.

Python file:
{source_code}
"""

    response = llm.invoke(prompt)

    fixed_code = clean_llm_output(response.content)

    fixed_code = ensure_module_docstring(fixed_code)

    return fixed_code


# ==========================================
# FIX SINGLE ISSUE (SURGICAL FIX)
# ==========================================
def fix_single_issue(source_code: str, issue_text: str):

    lines = source_code.splitlines()

    # -------------------------
    # D100 - Missing Module Docstring
    # -------------------------
    if "D100" in issue_text:
        return ensure_module_docstring(source_code)

    # -------------------------
    # Missing summary line
    # -------------------------
    if "missing a summary line" in issue_text.lower():

        match = re.search(r"in public function (\w+)", issue_text)

        if not match:
            return source_code

        func_name = match.group(1)

        tree = ast.parse(source_code)

        for node in ast.walk(tree):

            if isinstance(node, ast.FunctionDef) and node.name == func_name:

                if (
                    node.body
                    and isinstance(node.body[0], ast.Expr)
                    and isinstance(node.body[0].value, ast.Constant)
                    and isinstance(node.body[0].value.value, str)
                ):

                    original_doc = node.body[0].value.value

                    summary = generate_summary_from_function(func_name)

                    node.body[0].value.value = summary + "\n\n" + original_doc

        return ast.unparse(tree)

    # -------------------------
    # D400 / D401 - Missing Period
    # -------------------------
    if "D400" in issue_text or "D401" in issue_text:

        match = re.search(r"\((\d+)\)", issue_text)

        if match:

            line_no = int(match.group(1)) - 1

            if 0 <= line_no < len(lines):

                line = lines[line_no].rstrip()

                # Case: triple quotes
                if line.endswith('"""') or line.endswith("'''"):

                    quote = line[-3:]
                    content = line[:-3].rstrip()

                    if not content.endswith("."):
                        content += "."

                    lines[line_no] = content + quote

                # Case: single quote
                elif line.endswith('"') or line.endswith("'"):

                    quote = line[-1]
                    content = line[:-1].rstrip()

                    if not content.endswith("."):
                        content += "."

                    lines[line_no] = content + quote

                else:

                    if not line.endswith("."):
                        lines[line_no] = line + "."

        return "\n".join(lines)

    # -------------------------
    # D103 - Missing Function Docstring
    # -------------------------
    if "D103" in issue_text:

        match = re.search(r"in public function (\w+)", issue_text)

        if not match:
            return source_code

        func_name = match.group(1)

        tree = ast.parse(source_code)

        for node in ast.walk(tree):

            if isinstance(node, ast.FunctionDef) and node.name == func_name:

                indent = " " * node.col_offset
                insert_line = node.lineno

                docstring = f'{indent}    """{func_name} function."""'

                lines.insert(insert_line, docstring)

                break

        return "\n".join(lines)

    # -------------------------
    # Fallback
    # -------------------------
    return source_code