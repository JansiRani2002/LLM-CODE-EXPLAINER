import streamlit as st
import os
from dotenv import load_dotenv
from groq import Groq

from parser import parse_code
from prompt_builder import build_prompt

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

st.title("🧠 LLM-Powered Code Explainer (Groq Version)")
st.write("Paste any Python function and get a step-by-step explanation!")

code_input = st.text_area("Enter Python code:", height=250)

if st.button("Explain Code"):
    if not code_input.strip():
        st.error("Please paste some Python code.")
    else:
        with st.spinner("Analyzing code..."):
            parsed = parse_code(code_input)

            if "error" in parsed:
                st.error("Invalid Python code!")
            else:
                prompt = build_prompt(code_input, parsed)

                chat_completion = client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=[{"role": "user", "content": prompt}]
                )

                explanation = chat_completion.choices[0].message.content

                st.success("Explanation generated!")
                st.write(explanation)
