import streamlit as st
import pandas as pd

def render_complexity_view(functions, total_complexity):

    df = pd.DataFrame(functions)

    st.bar_chart(df.set_index("name")["complexity"])

    max_func = max(functions, key=lambda x: x["complexity"])
    # ==============================
    # Find Most Complex Function
    # ==============================
    if functions:
        max_complexity = max(f["complexity"] for f in functions)
        most_complex_names = [
            f["name"] for f in functions 
            if f["complexity"] == max_complexity
        ]
        most_complex_function = ", ".join(most_complex_names)
    else:
        most_complex_function = "N/A"
        max_complexity = 0

    st.markdown(f"""
    <div style="
        background:#273449;
        padding:20px;
        border-radius:14px;
        border:1px solid #334155;
        color:#F8FAFC;
    ">
        <b style="color:#A78BFA;">Most Complex Function:</b> 
        {most_complex_function} 
        (Complexity: {max_complexity})
    </div>
    """, unsafe_allow_html=True)

    st.write(f"Total Complexity: {total_complexity}")