import streamlit as st

def apply_slate_violet_theme():
    st.markdown("""
        <style>
        
        /* Main background */
        .stApp {
            background-color: #1E293B;
            color: #F8FAFC;
        }

        /* Sidebar */
        section[data-testid="stSidebar"] {
            background-color: #0F172A;
        }

        /* Metric cards */
        div[data-testid="metric-container"] {
            background-color: #273449;
            border: 1px solid #334155;
            padding: 15px;
            border-radius: 10px;
        }

        /* Buttons */
        .stButton>button {
            background-color: #8B5CF6;
            color: white;
            border-radius: 8px;
            border: none;
        }

        .stButton>button:hover {
            background-color: #A78BFA;
            color: white;
        }

        /* JSON container */
        .stJson {
            background-color: #273449;
            border-radius: 10px;
            padding: 10px;
        }

        /* Dataframe */
        .stDataFrame {
            background-color: #273449;
        }

        /* Headers */
        h1, h2, h3, h4 {
            color: #A78BFA;
        }

        </style>
    """, unsafe_allow_html=True)