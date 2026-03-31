from experiments.llm_backend import build_llm
import ast
import re


def remove_docstring_from_function(function_code):
    """
    Removes existing docstring from function before sending to LLM.
    """

    try:
        tree = ast.parse(function_code)

        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef):
                if (
                    len(node.body) > 0
                    and isinstance(node.body[0], ast.Expr)
                    and isinstance(node.body[0].value, ast.Constant)
                    and isinstance(node.body[0].value.value, str)
                ):
                    node.body.pop(0)

        return ast.unparse(tree)

    except Exception:
        return function_code


def build_docstring_prompt(function_code, style):

    function_code = remove_docstring_from_function(function_code)

    return f"""
You are an expert Python developer.

Generate a {style} style Python docstring.

STRICT RULES:
- The FIRST line MUST be a one sentence summary ending with a period.
- Leave one blank line after the summary.
- Follow the requested style strictly.
- Do NOT include triple quotes.
- Return ONLY the docstring content.

Style requirements:

Google:
Args:
    param (type): description.

NumPy:
Parameters
----------
param : type
    description

reStructuredText:
:param param: description
:type param: type

Function:
{function_code}
"""


# -----------------------------
# CLEAN LLM OUTPUT
# -----------------------------
def clean_generated_docstring(text: str):

    text = text.strip()

    # remove markdown blocks
    text = re.sub(r"```[a-zA-Z]*", "", text)
    text = text.replace("```", "")

    # remove triple quotes if returned
    if text.startswith('"""') and text.endswith('"""'):
        text = text[3:-3].strip()

    if text.startswith("'''") and text.endswith("'''"):
        text = text[3:-3].strip()

    return text


# -----------------------------
# ENSURE SUMMARY LINE
# -----------------------------
def ensure_summary_line(docstring, function_code):

    lines = [l.strip() for l in docstring.split("\n") if l.strip()]

    if not lines:
        return docstring

    first_line = lines[0]

    SECTION_HEADERS = (
        "Args:",
        "Arguments:",
        "Parameters",
        "Returns",
        "Raises",
        "Yields"
    )

    # If LLM starts with section header
    if first_line.startswith(SECTION_HEADERS):

        try:
            tree = ast.parse(function_code)

            for node in ast.walk(tree):
                if isinstance(node, ast.FunctionDef):

                    name = node.name.replace("_", " ").capitalize()
                    summary = f"{name} function."

                    return summary + "\n\n" + docstring

        except Exception:
            return "Function description.\n\n" + docstring

    # Ensure period at end
    if not first_line.endswith("."):
        lines[0] = first_line + "."

    return "\n".join(lines)

def ensure_returns_section(docstring):

    if "return" not in docstring.lower():

        docstring += "\n\nReturns:\n    Any: Result of the function."

    return docstring

# -----------------------------
# GENERATE DOCSTRING
# -----------------------------
def generate_docstring(function_code, style):

    llm = build_llm()

    prompt = build_docstring_prompt(function_code, style)

    try:
        response = llm.invoke(prompt)

        if hasattr(response, "content"):
            generated = response.content.strip()
        else:
            generated = str(response).strip()

    except Exception:
        return "Docstring generation failed. Check API connection."

    generated = clean_generated_docstring(generated)

    generated = ensure_summary_line(generated, function_code)

    generated = ensure_returns_section(generated)

    return generated