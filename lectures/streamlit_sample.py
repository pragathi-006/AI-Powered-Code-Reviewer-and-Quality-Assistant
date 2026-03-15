import streamlit as st

def main():
    st.title("Streamlit – Step 2")
    st.write("Hi Students")

    name = st.text_input("Enter your name:")

    st.write("You typed:", name)

if __name__ == "__main__":
    main()
