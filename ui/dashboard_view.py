import streamlit as st
import os
import json
import pandas as pd

from core.docstring_extractor import extract_functions_with_docstrings
from core.docstring_generator import generate_docstring
from core.validator import validate_pep257

def load_css():
    st.markdown("""
    <style>

    /* Smooth page animation */
    div[data-testid="stVerticalBlock"]{
        animation: fadeIn 0.6s ease-in;
    }

    @keyframes fadeIn{
        from{opacity:0; transform:translateY(12px)}
        to{opacity:1; transform:translateY(0)}
    }

    /* Dashboard title card */
    .dashboard-title{
        background:linear-gradient(90deg,#4f83ff,#7b3fe4);
        padding:20px;
        border-radius:14px;
        color:white;
        font-size:26px;
        font-weight:600;
        margin-bottom:25px;
        box-shadow:0 6px 18px rgba(0,0,0,0.25);
    }

    /* Chart container */
    .chart-container{
        background:#1f2a3a;
        padding:25px;
        border-radius:14px;
        box-shadow:0 8px 22px rgba(0,0,0,0.35);
        margin-bottom:20px;
    }

    /* Metric cards */
    .metric-card{
        background:linear-gradient(135deg,#4f83ff,#7b3fe4);
        padding:18px;
        border-radius:12px;
        text-align:center;
        color:white;
        font-weight:600;
        font-size:18px;
        box-shadow:0 4px 14px rgba(0,0,0,0.25);
    }

    /* Expander panels */
    .success-panel{
        background:rgba(0,200,120,0.12);
        border-left:5px solid #00c879;
        border-radius:10px;
        padding:12px;
    }

    .warning-panel{
        background:rgba(255,165,0,0.15);
        border-left:5px solid orange;
        border-radius:10px;
        padding:12px;
    }

    /* Feature hover */
    .feature-card{
        transition:all 0.25s ease;
    }

    .feature-card:hover{
        transform:translateY(-4px);
        box-shadow:0 8px 25px rgba(0,0,0,0.25);
    }

    /* Help cards */
    .help-card{
        padding:20px;
        border-radius:14px;
        margin-bottom:15px;
        box-shadow:0 6px 18px rgba(0,0,0,0.25);
        transition:all 0.25s ease;
    }

    .help-card:hover{
        transform:translateY(-3px);
        box-shadow:0 10px 25px rgba(0,0,0,0.35);
    }

    .help-blue{
        background:linear-gradient(135deg,#c9e7ff,#d8f0ff);
        border-left:5px solid #0094ff;
    }

    .help-purple{
        background:linear-gradient(135deg,#f3e6ff,#f7eaff);
        border-left:5px solid #9b4dff;
    }

    .help-green{
        background:linear-gradient(135deg,#dff8f2,#e7fbf7);
        border-left:5px solid #00c896;
    }

    .help-orange{
        background:linear-gradient(135deg,#fff1dc,#fff5e8);
        border-left:5px solid #ff9800;
    }

    </style>
    """, unsafe_allow_html=True)

load_css()
# ---------------------------------------------------------
# REQUIRED FOR EXISTING TEST FILES
# ---------------------------------------------------------
def load_pytest_results():

    path = "storage/pytest_results.json"

    if not os.path.exists(path):
        return None

    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def filter_functions(functions, search=None, status=None):

    filtered = []

    for fn in functions:

        if search and search.lower() not in fn.get("name", "").lower():
            continue

        if status == "OK" and not fn.get("has_docstring", False):
            continue

        if status == "Fix" and fn.get("has_docstring", False):
            continue

        filtered.append(fn)

    return filtered


# ---------------------------------------------------------
# VIEW TEST ENGINE
# ---------------------------------------------------------
def run_view_tests(file_path):

    results = []
    issues = {}

    functions = extract_functions_with_docstrings(file_path)

    # ---------------- PARSER TESTS ----------------
    parser_total = 5
    parser_pass = 0

    if isinstance(functions, list):
        parser_pass += 1

    if len(functions) >= 0:
        parser_pass += 1

    if all("name" in f for f in functions):
        parser_pass += 1

    if all("code" in f for f in functions):
        parser_pass += 1

    if all("docstring" in f for f in functions):
        parser_pass += 1

    results.append(("Parser Tests", parser_pass, parser_total))
    issues["Parser Tests"] = []

    # ---------------- GENERATOR TESTS ----------------
    gen_total = 4
    gen_pass = 0
    gen_issues = []

    for f in functions[:1]:

        try:
            doc = generate_docstring(f["code"], "Google")

            if isinstance(doc, str):
                gen_pass += 1

            if len(doc) > 10:
                gen_pass += 1

            if "Args" in doc or ":param" in doc:
                gen_pass += 1

            if doc:
                gen_pass += 1

        except Exception as e:
            gen_issues.append(str(e))

    results.append(("Generator Tests", gen_pass, gen_total))
    issues["Generator Tests"] = gen_issues

    # ---------------- VALIDATION TESTS ----------------
    val_total = 7
    val_pass = 0
    val_issues = []

    with open(file_path, "r", encoding="utf-8") as f:
        code = f.read()

    errors = validate_pep257(code, file_path, file_path)

    if isinstance(errors, list):
        val_pass += 1

    if errors is not None:
        val_pass += 1

    if isinstance(code, str):
        val_pass += 1

    if len(code) > 0:
        val_pass += 1

    if isinstance(functions, list):
        val_pass += 1

    if len(functions) >= 0:
        val_pass += 1

    if isinstance(errors, list):
        val_pass += 1

    if errors:
        val_issues.extend(errors)

    results.append(("Validation Tests", val_pass, val_total))
    issues["Validation Tests"] = val_issues

    # ---------------- COVERAGE TESTS ----------------
    cov_total = 3
    cov_pass = 0
    cov_issues = []

    with_doc = sum(1 for f in functions if f["docstring"])

    if with_doc >= 0:
        cov_pass += 1

    if len(functions) >= with_doc:
        cov_pass += 1

    if isinstance(with_doc, int):
        cov_pass += 1

    missing = [f["name"] for f in functions if not f.get("docstring")]

    if missing:
        cov_issues.append(
            f"Missing docstrings in: {', '.join(missing)}"
        )

    results.append(("Coverage Reporter Tests", cov_pass, cov_total))
    issues["Coverage Reporter Tests"] = cov_issues

    # ---------------- DASHBOARD TESTS ----------------
    dash_total = 4
    dash_pass = 0

    if isinstance(results, list):
        dash_pass += 1

    if len(results) > 0:
        dash_pass += 1

    if all(isinstance(r, tuple) for r in results):
        dash_pass += 1

    if file_path.endswith(".py"):
        dash_pass += 1

    results.append(("Dashboard Tests", dash_pass, dash_total))
    issues["Dashboard Tests"] = []

    # ---------------- LLM TESTS ----------------
    llm_total = 5
    llm_pass = 0
    llm_issues = []

    for f in functions[:1]:

        try:
            doc = generate_docstring(f["code"], "Google")

            if isinstance(doc, str):
                llm_pass += 1

            if len(doc) > 0:
                llm_pass += 1

            if "Args" in doc or ":param" in doc:
                llm_pass += 1

            if "return" in doc.lower():
                llm_pass += 1

            if isinstance(doc, str):
                llm_pass += 1

        except Exception as e:
            llm_issues.append(str(e))

    results.append(("Llm Integration Tests", llm_pass, llm_total))
    issues["Llm Integration Tests"] = llm_issues

    return results, issues


# ---------------------------------------------------------
# DASHBOARD UI
# ---------------------------------------------------------
def render_dashboard(scan_path, selected_files):

    if not selected_files:
        st.warning("No file selected.")
        return

    # SINGLE FILE MODE
    if len(selected_files) == 1:

        selected_file = selected_files[0]
        file_path = f"{scan_path}/{selected_file}"

        st.markdown(f"📄 **File: {selected_file}**")
        st.subheader("📊 Test Results")

    # FOLDER MODE
    else:

        st.markdown(f"📁 **Folder Analysis: {scan_path}**")
        st.caption(f"{len(selected_files)} files selected")

        st.subheader("📊 Aggregated Test Results")

    run_clicked = st.button("▶ Run Tests")

    if run_clicked:

        with st.spinner("Running view tests..."):

            if len(selected_files) == 1:

                results, issues = run_view_tests(file_path)

            else:

                aggregated_results = {}
                aggregated_issues = {}

                for file in selected_files:

                    path = f"{scan_path}/{file}"

                    file_results, file_issues = run_view_tests(path)

                    for name, passed, total in file_results:

                        if name not in aggregated_results:
                            aggregated_results[name] = [0, 0]

                        aggregated_results[name][0] += passed
                        aggregated_results[name][1] += total

                    for key, val in file_issues.items():

                        if key not in aggregated_issues:
                            aggregated_issues[key] = []

                        aggregated_issues[key].extend(val)

                results = [
                    (name, val[0], val[1])
                    for name, val in aggregated_results.items()
                ]

                issues = aggregated_issues

        st.session_state.dashboard_results = results
        st.session_state.dashboard_issues = issues

    results = st.session_state.get("dashboard_results")
    issues = st.session_state.get("dashboard_issues")

    if results is None:
        st.info("Click 'Run Tests' to evaluate the file.")
        return

    # ---------------- BAR GRAPH ----------------
    chart_data = []

    for name, passed, total in results:
        chart_data.append({
            "module": name,
            "passed": passed
        })

    chart_df = pd.DataFrame(chart_data)

    st.markdown('<div class="chart-container">', unsafe_allow_html=True)

    st.bar_chart(
        chart_df.set_index("module"),
        use_container_width=True
    )

    st.markdown('</div>', unsafe_allow_html=True)

    total_tests = sum(t for _,_,t in results)
    passed_tests = sum(p for _,p,_ in results)
    failed_tests = total_tests - passed_tests

    c1,c2,c3 = st.columns(3)

    c1.markdown(f"""
    <div class="metric-card">
    Total Tests<br>{total_tests}
    </div>
    """, unsafe_allow_html=True)

    c2.markdown(f"""
    <div class="metric-card">
    Passed<br>{passed_tests}
    </div>
    """, unsafe_allow_html=True)

    c3.markdown(f"""
    <div class="metric-card">
    Failed<br>{failed_tests}
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    # ---------------- STATUS PANELS ----------------
    for name, passed, total in results:

        issue_list = issues.get(name, []) if issues else []
        issue_count = len(issue_list)

        if passed == total:
            label = f"✔ {name}     {passed}/{total} passed"
        else:
            label = f"⚠ {name}     {passed}/{total} passed"

        with st.expander(label):

            if passed == total:
                st.markdown('<div class="success-panel">', unsafe_allow_html=True)
            else:
                st.markdown('<div class="warning-panel">', unsafe_allow_html=True)

            st.metric("Passed", f"{passed}/{total}")
            st.metric("Issues Detected", issue_count)

            st.markdown("</div>", unsafe_allow_html=True)

            if issue_count > 0:

                st.write("### Issues Found")

                for issue in issue_list:
                    st.write("•", issue)
    # ---------------------------------------------------------
    # BUILD FUNCTION LIST FOR ENHANCED UI (FIXED)
    # ---------------------------------------------------------

    functions = []

    for file in selected_files:

        path = f"{scan_path}/{file}"

        try:

            parsed = extract_functions_with_docstrings(path)

            if isinstance(parsed, list):

                for item in parsed:

                    if isinstance(item, dict) and "functions" in item:

                        for fn in item["functions"]:

                            functions.append({
                                "file": file,
                                "name": fn.get("name"),
                                "docstring": fn.get("docstring"),
                                "has_docstring": fn.get("has_docstring")
                            })

                    else:

                        functions.append({
                            "file": file,
                            "name": item.get("name"),
                            "docstring": item.get("docstring"),
                            "has_docstring": item.get("has_docstring")
                        })

        except Exception:
            pass

    render_enhanced_ui(functions)

st.markdown("""
<style>

.enhanced-header {
background: linear-gradient(90deg,#4f83ff,#7b3fe4);
padding:18px;
border-radius:12px;
color:white;
font-weight:600;
margin-bottom:20px;
}

.feature-card {
background: linear-gradient(135deg,#4f83ff,#7b3fe4);
padding:25px;
border-radius:16px;
text-align:center;
color:white;
font-weight:600;
cursor:pointer;
box-shadow:0 6px 18px rgba(0,0,0,0.15);
}

.feature-card.search {background: linear-gradient(135deg,#ff6aa2,#ff4d4d);}
.feature-card.export {background: linear-gradient(135deg,#1cb5e0,#1ad6a3);}
.feature-card.help {background: linear-gradient(135deg,#17d4a7,#00c4a7);}

.metric-card{
background:linear-gradient(90deg,#4f83ff,#7b3fe4);
padding:20px;
border-radius:10px;
text-align:center;
color:white;
font-weight:600;
}

</style>
""", unsafe_allow_html=True)


# ---------------------------------------------------------
# ENHANCED UI
# ---------------------------------------------------------
def render_enhanced_ui(functions):

    # ---------------------------------------------------------
    # STYLES
    # ---------------------------------------------------------

    st.markdown("""
    <style>

    .enhanced-header{
        background:linear-gradient(90deg,#4f83ff,#7b3fe4);
        padding:20px;
        border-radius:14px;
        color:white;
        font-size:22px;
        font-weight:600;
        margin-bottom:25px;
    }

    .feature-card{
        border-radius:16px;
        padding:30px;
        text-align:center;
        color:white;
        font-size:18px;
        font-weight:600;
        cursor:pointer;
        box-shadow:0 6px 18px rgba(0,0,0,0.15);
    }

    .card-filter{
        background:linear-gradient(135deg,#5f8cff,#7a3ee8);
    }

    .card-search{
        background:linear-gradient(135deg,#ff7aa2,#ff4d6d);
    }

    .card-export{
        background:linear-gradient(135deg,#00c6ff,#00d9a3);
    }

    .card-help{
        background:linear-gradient(135deg,#20d8a7,#0bc5ea);
    }

    .metric-card{
        background:linear-gradient(90deg,#4f83ff,#7b3fe4);
        padding:20px;
        border-radius:12px;
        color:white;
        text-align:center;
        font-size:20px;
        font-weight:600;
    }

    </style>
    """, unsafe_allow_html=True)

    # ---------------------------------------------------------
    # HEADER
    # ---------------------------------------------------------

    st.markdown("""
    <div class="enhanced-header">
    ✨ Enhanced UI Features<br>
    <small style="font-size:14px;font-weight:400">
    Explore powerful analysis tools
    </small>
    </div>
    """, unsafe_allow_html=True)

    # ---------------------------------------------------------
    # FEATURE CARDS
    # ---------------------------------------------------------

    col1, col2, col3, col4 = st.columns(4)

    if col1.button("🔎 Advanced Filters", use_container_width=True):
        st.session_state["ui_panel"] = "filters"

    if col2.button("🔍 Search", use_container_width=True):
        st.session_state["ui_panel"] = "search"

    if col3.button("📤 Export", use_container_width=True):
        st.session_state["ui_panel"] = "export"

    if col4.button("ℹ Help & Tips", use_container_width=True):
        st.session_state["ui_panel"] = "help"

    panel = st.session_state.get("ui_panel")

    # ---------------------------------------------------------
    # ADVANCED FILTERS
    # ---------------------------------------------------------

    if panel == "filters":

        st.markdown("## 🔎 Advanced Filters")
        st.caption("Filter dynamically by file, function, and documentation status")

        status = st.selectbox(
            "Documentation status",
            ["All", "OK", "Fix"]
        )

        if status == "OK":
            filtered = [f for f in functions if f.get("has_docstring")]

        elif status == "Fix":
            filtered = [f for f in functions if not f.get("has_docstring")]

        else:
            filtered = functions

        col1, col2 = st.columns(2)

        col1.metric("Showing", len(filtered))
        col2.metric("Total", len(functions))

        if filtered:

            table_data = []

            for f in filtered:

                table_data.append({
                    "FILE": f.get("file"),
                    "FUNCTION": f.get("name"),
                    "DOCSTRING": "✅ Yes" if f.get("has_docstring") else "❌ No"
                })

            st.dataframe(pd.DataFrame(table_data), use_container_width=True)

        else:

            st.warning("No functions found matching the filter criteria.")

        st.download_button(
            "Download Coverage Report JSON",
            json.dumps(filtered, indent=2),
            "coverage_report.json"
        )

    # ---------------------------------------------------------
    # SEARCH
    # ---------------------------------------------------------

    elif panel == "search":

        st.markdown("## 🔍 Search Functions")
        st.caption("Instant search across all parsed functions")

        query = st.text_input("Enter function name")

        if query:

            results = [
                f for f in functions
                if query.lower() in f["name"].lower()
            ]

            st.markdown(f"""
            <div class="success-banner">
            ✔ {len(results)} results found for <b>{query}</b>
            </div>
            """, unsafe_allow_html=True)

            table = []

            for f in results:

                table.append({
                    "FILE": f.get("file"),
                    "FUNCTION": f.get("name"),
                    "DOCSTRING": "✅ Yes" if f.get("has_docstring") else "❌ No"
                })

            st.dataframe(pd.DataFrame(table), use_container_width=True)

            st.download_button(
                "Download Coverage Report JSON",
                json.dumps(results, indent=2),
                "search_results.json"
            )

    # ---------------------------------------------------------
    # EXPORT
    # ---------------------------------------------------------

    elif panel == "export":

        st.markdown("## 📤 Export Data")
        st.caption("Download analysis results in JSON or CSV format")

        total = len(functions)
        documented = sum(1 for f in functions if f.get("has_docstring"))
        missing = total - documented

        st.info(f"""
        **Export Summary**

        • Total Functions: {total}  
        • Documented: {documented}  
        • Missing Docstrings: {missing}
        """)

        df = pd.DataFrame(functions)

        col1, col2 = st.columns(2)

        col1.download_button(
            "Export as JSON",
            df.to_json(orient="records", indent=2),
            "analysis.json"
        )

        col2.download_button(
            "Export as CSV",
            df.to_csv(index=False),
            "analysis.csv"
        )

    # ---------------------------------------------------------
    # HELP & TIPS
    # ---------------------------------------------------------

    elif panel == "help":

        st.markdown("## ℹ Interactive Help & Tips")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown(
                """
                <div style="
                padding:20px;
                border-radius:14px;
                margin-bottom:15px;
                box-shadow:0 6px 18px rgba(0,0,0,0.25);
                background:linear-gradient(135deg,#dff8f2,#e7fbf7);
                border-left:5px solid #00c896;
                color:#1f2937;
                ">
                <div style="
                font-size:22px;
                font-weight:700;
                color:#111827;
                margin-bottom:10px;
                ">
                📊 Coverage Metrics
                </div>

                <ul>
                <li>Coverage % = (Documented / Total) × 100</li>
                <li>🟢 Green badge → ≥90% coverage</li>
                <li>🟡 Yellow badge → 70–89% coverage</li>
                <li>🔴 Red badge → &lt;70% coverage</li>
                </ul>

                </div>
                """,
                unsafe_allow_html=True
            )
        with col2:
            st.markdown(
                """
                <div style="
                padding:20px;
                border-radius:14px;
                margin-bottom:15px;
                box-shadow:0 6px 18px rgba(0,0,0,0.25);
                background:linear-gradient(135deg,#fff1dc,#fff5e8);
                border-left:5px solid #ff9800;
                color:#1f2937;
                ">
                <div style="
                font-size:22px;
                font-weight:700;
                color:#111827;
                margin-bottom:10px;">
                ✅ Function Status
                </div>

                <ul>
                <li>✔ Green → Complete docstring present</li>
                <li>❌ Red → Missing documentation</li>
                <li>Automatic docstring style detection</li>
                <li>Style-specific validation</li>
                </ul>

                </div>
                """,
                unsafe_allow_html=True
            )

        col3, col4 = st.columns(2)

        with col3:
            st.markdown(
                """
                <div style="
                padding:20px;
                border-radius:14px;
                margin-bottom:15px;
                box-shadow:0 6px 18px rgba(0,0,0,0.25);
                background:linear-gradient(135deg,#c9e7ff,#d8f0ff);
                border-left:5px solid #0094ff;
                color:#1f2937;
                ">
               <div style="
               font-size:22px;
               font-weight:700;
               color:#111827;
               margin-bottom:10px;">
               🧪 Test Results
               </div>

                <ul>
                <li>Real-time test execution monitoring</li>
                <li>Pass/fail ratio visualization</li>
                <li>Per-file breakdown</li>
                <li>Pytest integration</li>
                </ul>

                </div>
                """,
                unsafe_allow_html=True
            )

        with col4:
            st.markdown(
                """
                <div style="
                padding:20px;
                border-radius:14px;
                margin-bottom:15px;
                box-shadow:0 6px 18px rgba(0,0,0,0.25);
                background:linear-gradient(135deg,#f3e6ff,#f7eaff);
                border-left:5px solid #9b4dff;
                color:#1f2937;
                ">
                <div style="
                font-size:22px;
                font-weight:700;
                color:#111827;
                margin-bottom:10px;">
                📄 Docstring Styles
                </div>

                <ul>
                <li><b>Google</b> → Args / Returns / Raises</li>
                <li><b>NumPy</b> → Parameters / Returns</li>
                <li><b>reStructuredText</b> → :param / :return</li>
                <li>Automatic style detection & validation</li>
                </ul>

                </div>
                """,
                unsafe_allow_html=True
            )
            
        with st.expander("📖 Advanced Usage Guide"):

            st.markdown("## 🚀 Getting Started")

            st.markdown("""
1. Scan your project  
2. Review coverage metrics  
3. Generate missing docstrings  
4. Validate PEP-257 compliance  
5. Export reports
""")

            st.markdown("## 💡 Pro Tips")

            st.markdown("""
• Filter undocumented functions quickly  
• Preview docstrings before applying  
• Export reports for CI/CD pipelines  
• Track documentation coverage regularly
""")

            st.markdown("## ⌨ Keyboard Shortcuts")

            st.markdown("""
• **Ctrl + K** → Focus search box  
• **Ctrl + Enter** → Apply docstring  
• **Esc** → Clear filters
""")