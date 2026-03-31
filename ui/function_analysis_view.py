import streamlit as st

def render_function_analysis_view(functions):
    st.markdown("""
    <style>

    .function-card {
        background-color: #273449;
        padding: 25px;
        border-radius: 14px;
        border: 1px solid #334155;
        color: #F8FAFC;
    }

    .function-card b {
        color: #A78BFA;
    }

    </style>
    """, unsafe_allow_html=True)
    
    selected_function = st.selectbox(
        "Select Function",
        [f["name"] for f in functions]
    )

    func = next(f for f in functions if f["name"] == selected_function)

    complexity = func["complexity"]

    if complexity <= 3:
        risk = "Low"
        color = "#15803D"
    elif complexity <= 7:
        risk = "Medium"
        color = "#C2410C"
    else:
        risk = "High"
        color = "#B91C1C"

    st.markdown(f"""
        <div style="
            background:#273449;
            padding:25px;
            border-radius:14px;
            border:1px solid #334155;
            color:#F8FAFC;
        ">
            <b style="color:#A78BFA;">Start Line:</b> {func.get('start_line','N/A')}<br><br>
            <b style="color:#A78BFA;">End Line:</b> {func.get('end_line','N/A')}<br><br>
            <b style="color:#A78BFA;">Complexity:</b> {complexity}<br><br>
            <b style="color:#A78BFA;">Has Docstring:</b> {func['has_docstring']}<br><br>
            <b style="color:{color}; font-size:16px;">
                Risk Level: {risk}
            </b>
        </div>
    """, unsafe_allow_html=True)