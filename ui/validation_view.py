# ui/validation_view.py

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os
import ast
from collections import Counter
from core.validator import validate_pep257
from core.pep_fixer import generate_pep257_fixed_code, fix_single_issue
from utils import read_file


# ==========================================================
# VALIDATION CACHE PER FILE
# ==========================================================
def get_file_issues(scan_path, file):

    file_path = os.path.join(scan_path, file)
    file_mtime = os.path.getmtime(file_path)

    issues_key = f"issues_{file}"
    mtime_key = f"mtime_{file}"

    if (
        issues_key not in st.session_state
        or mtime_key not in st.session_state
        or st.session_state[mtime_key] != file_mtime
    ):
        code = read_file(scan_path, file)
        issues = validate_pep257(code, file, scan_path)

        st.session_state[issues_key] = issues
        st.session_state[mtime_key] = file_mtime

    return st.session_state[issues_key]


# ==========================================================
# MAIN VALIDATION VIEW
# ==========================================================
def render_validation_view(scan_path, selected_files):

    st.title("🛡 PEP-257 Validation")

    if not selected_files:
        st.warning("No files selected.")
        return

    if "fix_target_file" not in st.session_state:
        st.session_state["fix_target_file"] = None

    if st.session_state["fix_target_file"] is not None:
        selected_files = [st.session_state["fix_target_file"]]

    chart_type = st.radio(
        "Select Chart Type",
        ["Bar Chart", "Pie Chart"],
        horizontal=True
    )

    # ==========================================================
    # MULTI FILE MODE
    # ==========================================================
    if len(selected_files) > 1:

        st.subheader("📂 Multi-File Validation Overview")

        file_error_counts = {}

        for file in selected_files:

            issues = get_file_issues(scan_path, file)
            count = len(issues)

            file_error_counts[file] = count

            status = "✔ No Issues" if count == 0 else f"❌ {count} Issues"

            col1, col2 = st.columns([4, 1])

            with col1:
                st.write(f"📄 **{file}** — {status}")

            if count > 0:
                with col2:
                    if st.button("Fix Issues", key=f"fix_btn_{file}"):
                        st.session_state.fix_target_file = file
                        st.rerun()

        if chart_type == "Bar Chart":

            df = pd.DataFrame({
                "File": list(file_error_counts.keys()),
                "Violations": list(file_error_counts.values())
            })

            st.bar_chart(df.set_index("File"), use_container_width=True)

        else:

            filtered = {k: v for k, v in file_error_counts.items() if v > 0}

            sizes = list(filtered.values())
            labels = list(filtered.keys())

            if sum(sizes) == 0:
                st.success("✔ No issues found in selected files.")
            else:
                fig, ax = plt.subplots()
                ax.pie(
                    sizes,
                    labels=labels,
                    autopct='%1.1f%%',
                    colors=["#F87171", "#FBBF24", "#34D399"]
                )
                ax.set_title("Error Distribution by File")
                st.pyplot(fig)

        return

    # ==========================================================
    # SINGLE FILE MODE
    # ==========================================================
    selected_file = selected_files[0]
    file_path = os.path.join(scan_path, selected_file)

    issues = get_file_issues(scan_path, selected_file)

    # ==========================================================
    # STATUS CARD
    # ==========================================================
    status_color = "#34D399" if not issues else "#F87171"
    status_text = "OK" if not issues else "Fix Required"

    st.markdown(f"""
    <div style="
        background:#273449;
        padding:18px;
        border-radius:14px;
        border:1px solid #334155;
        color:#F8FAFC;
        margin-bottom:20px;">
        <b>{selected_file}</b>
        <span style="color:{status_color}; font-weight:600; margin-left:10px;">
            ● {status_text}
        </span>
    </div>
    """, unsafe_allow_html=True)

    # ==========================================================
    # CHARTS
    # ==========================================================
    if chart_type == "Bar Chart":

        compliant = 1 if not issues else 0
        violations = len(issues)

        chart_data = pd.DataFrame({
            "Status": ["Compliant", "Violations"],
            "Count": [compliant, violations]
        })

        st.bar_chart(chart_data.set_index("Status"), use_container_width=True)

    else:

        if issues:

            func_errors = []

            for issue in issues:
                if "public function" in issue:
                    func_name = issue.split("public function")[-1].strip()
                elif "module level" in issue:
                    func_name = "module"
                else:
                    func_name = "other"

                func_errors.append(func_name)

            counts = Counter(func_errors)

            labels = list(counts.keys())
            sizes = list(counts.values())

            fig, ax = plt.subplots(figsize=(3.5, 3.5))

            colors = [
                "#8B5CF6",
                "#F87171",
                "#FBBF24",
                "#34D399",
                "#60A5FA"
            ]

            ax.pie(
                sizes,
                labels=labels,
                autopct=lambda p: f'{p:.0f}%' if p > 0 else '',
                colors=colors[:len(sizes)],
                startangle=90,
                wedgeprops={"edgecolor": "white", "linewidth": 1}
            )

            ax.set_title(
                "Function-wise Error Distribution",
                fontsize=11,
                fontweight="bold"
            )

            ax.axis("equal")
            st.pyplot(fig)

        else:
            st.success("✔ No issues to display.")

    # ==========================================================
    # ISSUE LIST + FIX
    # ==========================================================
    if issues:

        st.markdown("### ❌ Detected Issues")

        for idx, issue in enumerate(issues):

            st.markdown(f"""
            <div style="
                background:#7F1D1D;
                padding:14px;
                border-radius:10px;
                color:#FECACA;
                margin-bottom:10px;
                border:1px solid #991B1B;
                font-family:monospace;">
                {issue}
            </div>
            """, unsafe_allow_html=True)

            if st.button(
                f"Fix Issue {idx+1}",
                key=f"{selected_file}_fix_{idx}"
            ):

                # Always read latest code before fixing
                source_code = read_file(scan_path, selected_file)

                updated_code = fix_single_issue(source_code, issue)

                try:
                    ast.parse(updated_code)

                    with open(file_path, "w", encoding="utf-8") as f:
                        f.write(updated_code)

                    st.session_state.pop(f"issues_{selected_file}", None)

                    st.success("Issue fixed and saved automatically.")

                except SyntaxError:
                    st.error("Fix would break Python syntax. File not modified.")

                st.rerun()

        st.markdown("---")

        if st.button(
            "🤖 Auto Fix All Issues",
            key=f"{selected_file}_autofix"
        ):

            source_code = read_file(scan_path, selected_file)

            updated_code = generate_pep257_fixed_code(source_code)

            try:
                ast.parse(updated_code)

                with open(file_path, "w", encoding="utf-8") as f:
                    f.write(updated_code)

                st.session_state.pop(f"issues_{selected_file}", None)

                st.success("All issues fixed and saved automatically.")

            except SyntaxError:
                st.error("Generated code is invalid. File not modified.")

            st.rerun()

    else:
        st.success("✔ No PEP-257 issues found.")
        st.session_state["fix_target_file"] = None

    # ==========================================================
    # DOWNLOAD MODIFIED FILE
    # ==========================================================
    updated_code = read_file(scan_path, selected_file)

    st.markdown("---")

    st.download_button(
        label="⬇ Download Fixed File",
        data=updated_code,
        file_name=f"modified_{selected_file}",
        mime="text/x-python",
        key=f"download_{selected_file}"
    )