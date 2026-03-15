import streamlit as st
from datetime import datetime


def render_metrics_view(selected_file, functions, report):

    # ======================================================
    # LOCAL CSS FOR CARDS
    # ======================================================
    st.markdown("""
        <style>

        .section-card {
            background-color: #273449;
            padding: 18px;
            border-radius: 12px;
            border: 1px solid #334155;
            color: #F8FAFC;
            font-size: 15px;
        }

        .kpi-card {
            background-color: #273449;
            padding: 25px;
            border-radius: 14px;
            border: 1px solid #334155;
            text-align: center;
        }

        </style>
    """, unsafe_allow_html=True)

    # ======================================================
    # EXECUTIVE SUMMARY STRIP
    # ======================================================
    st.markdown(f"""
    <div class="section-card">
        <b>Total Functions:</b> {report['total_functions']} &nbsp; | &nbsp;
        <b>Total Classes:</b> {report['total_classes']} &nbsp; | &nbsp;
        <b>Total Complexity:</b> {report['total_complexity']} &nbsp; | &nbsp;
        <b>Coverage:</b> {report['coverage_percent']}%
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ======================================================
    # KPI SECTION
    # ======================================================
    col1, col2 = st.columns(2)

    mi = report["maintainability_index"]
    coverage = report["coverage_percent"]

    # Maintainability Color Logic
    if mi >= 85:
        mi_color = "#34D399"   # Emerald
        mi_label = "Excellent"
    elif mi >= 65:
        mi_color = "#FBBF24"   # Amber
        mi_label = "Good"
    else:
        mi_color = "#F87171"   # Soft Red
        mi_label = "Poor"

    # Coverage Color Logic
    if coverage >= 80:
        cov_color = "#34D399"
        cov_label = "High"
    elif coverage >= 50:
        cov_color = "#FBBF24"
        cov_label = "Moderate"
    else:
        cov_color = "#F87171"
        cov_label = "Low"

    # Maintainability Card
    col1.markdown(f"""
    <div class="kpi-card">
        <div style="font-size:16px;color:#D1D5DB;">
            Maintainability Index
        </div>
        <div style="font-size:48px;font-weight:bold;color:{mi_color};margin-top:10px;">
            {mi}
        </div>
        <div style="color:{mi_color};font-weight:600;margin-top:8px;">
            {mi_label}
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Coverage Card
    col2.markdown(f"""
    <div class="kpi-card">
        <div style="font-size:16px;color:#D1D5DB;">
            Documentation Coverage
        </div>
        <div style="font-size:48px;font-weight:bold;color:{cov_color};margin-top:10px;">
            {coverage}%
        </div>
        <div style="color:{cov_color};font-weight:600;margin-top:8px;">
            {cov_label}
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ======================================================
    # INSIGHT MESSAGE
    # ======================================================
    st.markdown("<br>", unsafe_allow_html=True)

    if coverage < 50:
        st.warning("⚠ Documentation coverage is critically low. Consider adding docstrings.")
    elif coverage < 80:
        st.info("ℹ Documentation coverage is moderate. Improvement recommended.")
    else:
        st.success("✔ Documentation coverage is strong and healthy.")

    st.markdown("---")

    # ======================================================
    # FUNCTION DETAILS
    # ======================================================
    st.subheader("🔍 Function Details")

    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.json(functions)
    st.markdown('</div>', unsafe_allow_html=True)

    # ======================================================
    # TIMESTAMP
    # ======================================================
    st.markdown(f"""
    <div style="margin-top:20px;font-size:12px;color:#9CA3AF;">
        Last Scan: {datetime.now().strftime('%Y-%m-%d %I:%M %p')}
    </div>
    """, unsafe_allow_html=True)