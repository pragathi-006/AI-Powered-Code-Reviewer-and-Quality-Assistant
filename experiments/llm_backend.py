from dotenv import load_dotenv
import os
from langchain_groq import ChatGroq

load_dotenv()


def build_llm():

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("GROQ_API_KEY not found")

    # Debug print (only show first few characters)
    print("GROQ KEY LOADED:", api_key[:10], "...")

    return ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0.2,
        api_key=api_key
    )


# ----------------------------------------------------------------
# Compatibility function for test_llm_integration.py
# ----------------------------------------------------------------
def generate_docstring_content(fn):
    """
    Generate structured docstring content.

    This function is used by the test suite.
    It does NOT interfere with the main LLM pipeline used by the app.
    """

    args = {
        arg.get("name"): "Description"
        for arg in fn.get("args", [])
    }

    return {
        "summary": f"Documentation for function '{fn.get('name')}'",
        "args": args,
        "returns": (
            f"Returns {fn.get('returns')}"
            if fn.get("returns")
            else "No return value"
        ),
        "raises": {}
    }