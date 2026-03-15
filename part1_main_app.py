import streamlit as st
from radon.metrics import mi_visit
from streamlit_autorefresh import st_autorefresh

from utils.theme_utils import apply_slate_violet_theme
from ui.validation_view import render_validation_view
from ui.doc_strings_view import render_docstrings_view

from core import extract_structure, attach_complexity, calculate_metrics
from utils import load_python_files, read_file, save_json_report

from ui import (
    render_metrics_view,
    render_complexity_view,
    render_function_analysis_view,
    render_file_analysis_view,
)
from ui.dashboard_view import render_dashboard

# ================= PAGE CONFIG =================

st.set_page_config(page_title="AI Code Reviewer", layout="wide")

apply_slate_violet_theme()

# =====================================================
# SLATE + VIOLET THEME
# =====================================================

st.markdown("""
<style>

/* Background */
[data-testid="stAppViewContainer"] {
    background-color: #1E293B;
    color: #F8FAFC;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #0F172A;
}

[data-testid="stSidebar"] * {
    color: #E2E8F0 !important;
}

/* Headings */
h1, h2, h3 {
    color: #F8FAFC !important;
}

/* Section Card */
.section-card {
    background-color: #273449;
    padding: 18px;
    border-radius: 14px;
    border: 1px solid #334155;
    margin-bottom: 18px;
    color: #F8FAFC;
}

/* KPI Card */
.kpi-card {
    background-color: #273449;
    padding: 25px;
    border-radius: 16px;
    border: 1px solid #334155;
    text-align: center;
    color: #F8FAFC;
}

/* Buttons */
.stButton>button {
    background-color: #8B5CF6;
    color: white;
    border-radius: 8px;
    border: none;
    font-weight: 600;
}

.stButton>button:hover {
    background-color: #7C3AED;
}

/* JSON */
pre {
    background-color: #0F172A !important;
    color: #E2E8F0 !important;
    border-radius: 8px;
    padding: 12px;
}

</style>
""", unsafe_allow_html=True)


# ================= SESSION STATE =================

if "scanned" not in st.session_state:
    st.session_state.scanned = False


# ================= SIDEBAR =================

st.sidebar.title("🧠 AI Code Reviewer")

view_option = st.sidebar.selectbox(
    "Select View",
    [
        "📊 Metrics",
        "📈 Complexity Dashboard",
        "🔎 Validation",
        "🧠 Function Analysis",
        "📁 File Analysis",
        "📄 Docstrings",
        "🧭 Dashboard"
    ]
)


# ================= AUTO REFRESH CONTROL =================

# ================= AUTO REFRESH CONTROL =================

# ================= AUTO REFRESH CONTROL =================

# Disable auto refresh on Dashboard to prevent result reset
if view_option == "🧭 Dashboard":
    pass

else:

    if view_option == "📄 Docstrings":
        st_autorefresh(interval=60000, key="global_auto_refresh")

    else:
        st_autorefresh(interval=5000, key="global_auto_refresh")


# ================= SCAN SETTINGS =================

scan_path = st.sidebar.text_input("Path to scan", "examples")

mode = st.sidebar.radio(
    "Select Mode",
    ["📂 Scan Entire Folder", "📄 Select Specific Files"]
)

files = load_python_files(scan_path)

if mode == "📂 Scan Entire Folder":
    selected_files = files
else:
    selected_files = st.sidebar.multiselect("Select Files", files)


output_path = st.sidebar.text_input(
    "Output JSON path",
    "storage/review_logs.json"
)

if st.sidebar.button("Scan"):
    st.session_state.scanned = True
    st.sidebar.success("Scan completed")


# ================= MAIN =================

if not st.session_state.scanned:

    st.title("📊 Code Metrics")
    st.info("Run a scan first")

else:

    st.title(view_option)

    # ---------- VALIDATION VIEW ----------

    if view_option == "🔎 Validation":
        render_validation_view(scan_path, selected_files)

    # ---------- DOCSTRING VIEW ----------

    elif view_option == "📄 Docstrings":
        render_docstrings_view(scan_path, selected_files)

    # ---------- DASHBOARD VIEW ----------
    elif view_option == "🧭 Dashboard":
        render_dashboard(scan_path, selected_files)

    # ---------- OTHER VIEWS ----------

    else:

        for selected_file in selected_files:

            st.markdown(
                f"""
                <div style="
                    background:#0F172A;
                    padding:10px 16px;
                    border-radius:8px;
                    border:1px solid #334155;
                    margin-top:20px;
                    margin-bottom:10px;
                    font-weight:600;
                    font-size:18px;
                    color:#A78BFA;">
                    📄 File: {selected_file}
                </div>
                """,
                unsafe_allow_html=True
            )

            source_code = read_file(scan_path, selected_file)

            functions, classes = extract_structure(source_code)

            functions = attach_complexity(source_code, functions)

            maintainability_index = round(mi_visit(source_code, True), 2)

            report = calculate_metrics(
                functions,
                classes,
                selected_file,
                maintainability_index
            )

            save_json_report(output_path, report)

            if view_option == "📊 Metrics":
                render_metrics_view(selected_file, functions, report)

            elif view_option == "📈 Complexity Dashboard":
                render_complexity_view(functions, report["total_complexity"])

            elif view_option == "🧠 Function Analysis":
                render_function_analysis_view(functions)

            elif view_option == "📁 File Analysis":
                render_file_analysis_view(report)

            st.markdown("<hr>", unsafe_allow_html=True)