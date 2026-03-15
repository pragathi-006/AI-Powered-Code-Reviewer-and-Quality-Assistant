import streamlit as st
import pandas as pd

def render_file_analysis_view(report):
    
    structure_df = pd.DataFrame({
        "Metric": ["File Name", "Total Functions", "Total Classes"],
        "Value": [
            report["file_name"],
            report["total_functions"],
            report["total_classes"]
        ]
    })

    documentation_df = pd.DataFrame({
        "Metric": [
            "Documented Functions",
            "Undocumented Functions",
            "Coverage (%)"
        ],
        "Value": [
            report["functions_with_doc"],
            report["functions_without_doc"],
            report["coverage_percent"]
        ]
    })

    complexity_df = pd.DataFrame({
        "Metric": [
            "Total Complexity",
            "Maintainability Index"
        ],
        "Value": [
            report["total_complexity"],
            report["maintainability_index"]
        ]
    })

    st.subheader("Structure")
    st.dataframe(structure_df, hide_index=True)

    st.subheader("Documentation")
    st.dataframe(documentation_df, hide_index=True)

    st.subheader("Complexity & Quality")
    st.dataframe(complexity_df, hide_index=True)

    csv_data = pd.concat(
        [structure_df, documentation_df, complexity_df]
    ).to_csv(index=False)

    st.download_button(
        label="Download File Analysis Report (CSV)",
        data=csv_data,
        file_name=f"{report['file_name']}_analysis.csv",
        mime="text/csv"
    )