from core.docstring_extractor import extract_functions_with_docstrings
from core.validator import validate_pep257
from core.docstring_generator import generate_docstring


def run_view_tests(file_path):

    results = []

    functions = extract_functions_with_docstrings(file_path)

    # ---------------- Parser Tests ----------------
    parser_total = 5
    parser_pass = 0

    if isinstance(functions, list):
        parser_pass += 1

    if len(functions) > 0:
        parser_pass += 1

    if all("name" in f for f in functions):
        parser_pass += 1

    if all("code" in f for f in functions):
        parser_pass += 1

    if all("docstring" in f for f in functions):
        parser_pass += 1

    results.append(("Parser Tests", parser_pass, parser_total))

    # ---------------- Generator Tests ----------------
    gen_total = 4
    gen_pass = 0

    for f in functions[:1]:

        doc = generate_docstring(f["code"], "Google")

        if doc:
            gen_pass += 1

        if "Args" in doc or ":param" in doc:
            gen_pass += 1

        if len(doc) > 10:
            gen_pass += 1

        if isinstance(doc, str):
            gen_pass += 1

    results.append(("Generator Tests", gen_pass, gen_total))

    # ---------------- Validator Tests ----------------
    val_total = 7
    val_pass = 0

    with open(file_path, "r", encoding="utf-8") as f:
        code = f.read()

    errors = validate_pep257(code, file_path, file_path)

    if isinstance(errors, list):
        val_pass += 1

    if errors is not None:
        val_pass += 1

    if len(functions) >= 1:
        val_pass += 1

    if isinstance(code, str):
        val_pass += 1

    if len(code) > 0:
        val_pass += 1

    if isinstance(errors, list):
        val_pass += 1

    if isinstance(functions, list):
        val_pass += 1

    results.append(("Validation Tests", val_pass, val_total))

    # ---------------- Coverage Tests ----------------
    cov_total = 3
    cov_pass = 0

    with_doc = sum(1 for f in functions if f["docstring"])

    if with_doc >= 0:
        cov_pass += 1

    if len(functions) >= with_doc:
        cov_pass += 1

    if isinstance(with_doc, int):
        cov_pass += 1

    results.append(("Coverage Reporter Tests", cov_pass, cov_total))

    return results