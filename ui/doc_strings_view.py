import streamlit as st

from core.docstring_extractor import extract_functions_with_docstrings
from core.docstring_writer import apply_docstring
from core.docstring_generator import generate_docstring
from utils.file_loader import load_python_files


def render_docstrings_view(scan_path, selected_files):

    st.header("📝 AI Docstring Generator")

    # ---------- SESSION STATE ----------

    if "generated_docstring" not in st.session_state:
        st.session_state.generated_docstring = ""

    if "previous_function" not in st.session_state:
        st.session_state.previous_function = None

    if "previous_style" not in st.session_state:
        st.session_state.previous_style = None

    if "status_message" not in st.session_state:
        st.session_state.status_message = ""

    # ---------- STYLE SELECT ----------

    style = st.radio(
        "Select Docstring Style",
        ["Google", "NumPy", "reStructuredText"],
        horizontal=True
    )

    if st.session_state.previous_style != style:
        st.session_state.generated_docstring = ""
        st.session_state.previous_style = style

    # ---------- FILE SELECT ----------

    files = load_python_files(scan_path)

    if not files:
        st.warning("No Python files found.")
        return

    # -------- DEFAULT FILE FIX --------

    default_index = 0

    if selected_files:
        default_file = selected_files[0]
        if default_file in files:
            default_index = files.index(default_file)

    selected_file = st.selectbox(
        "Select Project File",
        files,
        index=default_index
    )

    file_path = f"{scan_path}/{selected_file}"

    # ---------- FUNCTION EXTRACTION ----------

    try:
        functions = extract_functions_with_docstrings(file_path)
    except SyntaxError:
        st.error("The file currently contains invalid Python syntax.")
        st.info("Please fix syntax errors in Validation view first.")
        return

    if not functions:
        st.warning("No functions found.")
        return

    function_names = [f["name"] for f in functions]

    selected_function = st.selectbox("Select Function", function_names)

    selected_func = next(
        (f for f in functions if f["name"] == selected_function),
        None
    )

    if selected_func is None:
        st.warning("Function not found.")
        return

    function_code = selected_func["code"]
    docstring = selected_func["docstring"]

    if st.session_state.previous_function != selected_function:
        st.session_state.generated_docstring = ""
        st.session_state.previous_function = selected_function

    # ---------- FUNCTION CODE ----------

    st.subheader("Function Code")
    st.code(function_code, language="python")

    # ---------- BUTTONS ----------

    st.write("")

    col1, col2, col3 = st.columns(3)

    generate_clicked = col1.button("✨ Generate")
    apply_clicked = col2.button("✅ Apply")
    apply_file_clicked = col3.button("🚀 Apply to File")

    # ---------- GENERATE DOCSTRING ----------

    if generate_clicked:

        with st.spinner("Generating docstring..."):
            generated = generate_docstring(function_code, style)

        st.session_state.generated_docstring = generated
        st.session_state.status_message = "Docstring generated successfully!"

    # ---------- APPLY SINGLE ----------

    if apply_clicked:

        if not st.session_state.generated_docstring:
            st.session_state.status_message = "Generate docstring first."
        else:

            apply_docstring(
                file_path,
                selected_function,
                st.session_state.generated_docstring
            )

            st.session_state.status_message = "Docstring applied successfully!"

    # ---------- APPLY ENTIRE FILE ----------

    if apply_file_clicked:

        progress = st.progress(0)

        total = len(functions)

        # Read file only once
        with open(file_path, "r", encoding="utf-8") as f:
            file_content = f.read()

        updated_content = file_content

        for i, func in enumerate(functions):

            if func["name"] == selected_function and st.session_state.generated_docstring:

                updated_content = apply_docstring(
                    updated_content,
                    func["name"],
                    st.session_state.generated_docstring
                )

            else:

                generated = generate_docstring(func["code"], style)

                updated_content = apply_docstring(
                    updated_content,
                    func["name"],
                    generated
                )

            progress.progress((i + 1) / total)

        # Write file only once
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(updated_content)

        progress.progress(1.0)

        st.session_state.status_message = "Docstrings generated for entire file!"

    # ---------- PREVIEW ----------

    st.divider()
    st.subheader("Docstring Preview")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Current Docstring")

        if docstring:
            st.code(docstring)
        else:
            st.info("No docstring present")

    with col2:
        st.subheader("Generated Docstring")

        if st.session_state.generated_docstring:
            st.code(st.session_state.generated_docstring)
        else:
            st.info("Click Generate to create docstring")

    # ---------- STATUS MESSAGE ----------

    if st.session_state.status_message:

        if "successfully" in st.session_state.status_message:
            st.success(st.session_state.status_message)
        else:
            st.warning(st.session_state.status_message)

        st.session_state.status_message = ""