```python
import streamlit as st

from lexer import tokenize
from parser import syntax_check
from semantic import semantic_check
from code_generator import generate_intermediate_code
from python_generator import generate_python_code


st.set_page_config(
    page_title="Roman Code Compiler",
    page_icon="💻",
    layout="wide"
)

st.title("💻 Roman Code Compiler")
st.write("Write Roman Urdu commands and convert them into Python code.")

default_code = """number lo age
age = 20
age dikhao

agar age 18 se bara ho
    "You are eligible" dikhao
warna
    "You are not eligible" dikhao
khatam
"""

code = st.text_area(
    "Write your Roman Code:",
    value=default_code,
    height=250
)

if st.button("🚀 Compile Code", type="primary"):

    if not code.strip():
        st.warning("Please enter some code first.")

    else:
        try:
            st.subheader("1. Lexical Analysis")
            tokens = tokenize(code)
            st.success("Lexical analysis completed!")
            st.code(str(tokens), language="text")

            st.subheader("2. Syntax Analysis")
            syntax_result = syntax_check(code)
            st.success(syntax_result)

            st.subheader("3. Semantic Analysis")
            symbol_table = semantic_check(code)
            st.success("Semantic analysis completed!")
            st.json(symbol_table)

            st.subheader("4. Intermediate Code (TAC)")
            intermediate_code = generate_intermediate_code(code)
            st.success("Intermediate code generated!")
            st.code(str(intermediate_code), language="text")

            st.subheader("5. Python Code Generation")
            python_code = generate_python_code(code)
            st.success("Python code generated successfully!")
            st.code(python_code, language="python")

            st.download_button(
                label="Download Python Code",
                data=python_code,
                file_name="generated_code.py",
                mime="text/x-python"
            )

        except Exception as error:
            st.error(f"Compilation Error: {error}")

st.divider()
st.caption("Roman Code Compiler | Roman Urdu Programming Language")
```