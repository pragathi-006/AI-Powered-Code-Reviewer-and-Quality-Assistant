import streamlit as st
import ast
import os
from radon.complexity import cc_visit
from radon.metrics import mi_visit
import pandas as pd

st.set_page_config(page_title="AI Code Reviewer", layout="wide")

# -----------------------------
# SESSION STATE INIT
# -----------------------------
if "scanned" not in st.session_state:
    st.session_state.scanned = False

if "show_report" not in st.session_state:
    st.session_state.show_report = False

# -----------------------------
# SIDEBAR
# -----------------------------
st.sidebar.title("🧠 AI Code Reviewer")

st.sidebar.subheader("Select View")
st.sidebar.selectbox("View", ["Metrics"])

st.sidebar.subheader("Path to scan")
st.sidebar.text("examples")

st.sidebar.subheader("Output JSON path")
st.sidebar.text("storage/review_logs.json")

available_files = ["sample_a.py", "sample_b.py"]
selected_file = st.sidebar.selectbox("Select File", available_files)

# Scan button only activates first page
if st.sidebar.button("Scan"):
    st.session_state.scanned = True

# Reset coverage view when file changes
if "last_file" not in st.session_state:
    st.session_state.last_file = selected_file

if st.session_state.last_file != selected_file:
    st.session_state.show_report = False
    st.session_state.last_file = selected_file

# -----------------------------
# FIRST PAGE
# -----------------------------
if not st.session_state.scanned:

    st.title("📊 Code Metrics")
    st.info("Run a scan first")

# -----------------------------
# MAIN PAGE (AFTER SCAN)
# -----------------------------
else:

    file_path = os.path.join("examples", selected_file)

    # ALWAYS re-read file (so edits reflect automatically)
    with open(file_path, "r", encoding="utf-8") as f:
        source_code = f.read()

    tree = ast.parse(source_code)
    complexity_results = cc_visit(source_code)

    # Maintainability Index
    maintainability_index = round(mi_visit(source_code, True), 2)

    functions = []
    classes = []

    # -----------------------------
    # AST EXTRACTION
    # -----------------------------
    for node in ast.walk(tree):

        if isinstance(node, ast.ClassDef):
            classes.append({
                "name": node.name,
                "docstring": ast.get_docstring(node) is not None
            })

        if isinstance(node, ast.FunctionDef):

            complexity_value = next(
                (c.complexity for c in complexity_results if c.name == node.name),
                1
            )

            functions.append({
                "name": node.name,
                "start_line": node.lineno,
                "end_line": node.end_lineno,
                "complexity": complexity_value,
                "docstring": ast.get_docstring(node) is not None
            })

    # -----------------------------
    # CALCULATIONS
    # -----------------------------
    total_functions = len(functions)
    total_classes = len(classes)
    total_complexity = sum(f["complexity"] for f in functions)

    functions_with_doc = sum(1 for f in functions if f["docstring"])
    functions_without_doc = total_functions - functions_with_doc
    classes_with_doc = sum(1 for c in classes if c["docstring"])

    coverage = (
        (functions_with_doc / total_functions) * 100
        if total_functions > 0 else 0
    )

    # -----------------------------
    # MAIN CONTENT
    # -----------------------------
    st.title("📊 Code Metrics")

    # Maintainability
    st.subheader("Maintainability Index")
    st.write(f"### {maintainability_index}")

    st.markdown("---")

    # Function Details
    st.subheader("🔍 Function Details")
    st.json(functions)

    st.markdown("---")

    # Button to show coverage + summary
    if st.button("Download Coverage Report"):
        st.session_state.show_report = True

    # -----------------------------
    # COVERAGE + SUMMARY (Only After Button Click)
    # -----------------------------
    if st.session_state.show_report:

        st.subheader("📊 Coverage Report")

        st.write(f"**Total Functions:** {total_functions}")
        st.write(f"🟢 **Documented Functions:** {functions_with_doc}")
        st.write(f"🔴 **Undocumented Functions:** {functions_without_doc}")

        if coverage >= 80:
            color = "green"
        elif coverage >= 50:
            color = "orange"
        else:
            color = "red"

        st.markdown(
            f"""
            <b>Documentation Coverage:</b>
            <span style="color:{color}; font-weight:600;">
                {coverage:.2f}%
            </span>
            """,
            unsafe_allow_html=True
        )

        st.markdown("---")

        # Summary Table (No row numbers)
        st.subheader("📑 Summary")

        summary_df = pd.DataFrame({
            "Metric": [
                "Total Functions",
                "Total Classes",
                "Total Complexity",
                "Functions With Docstring",
                "Classes With Docstring"
            ],
            "Value": [
                total_functions,
                total_classes,
                total_complexity,
                functions_with_doc,
                classes_with_doc
            ]
        })

        st.dataframe(summary_df, hide_index=True)

        st.sidebar.success("Scan completed")