import streamlit as st
import os
from dotenv import load_dotenv
from PyPDF2 import PdfReader
from groq import Groq

# Load API key
load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

st.set_page_config(page_title="Academic Assistant", layout="wide")
st.title("📚 Intelligent Academic Assistant (Llama 3 + Groq)")

# Sidebar
mode = st.sidebar.selectbox(
    "Choose Mode",
    ["Ask Question", "Summarize Text", "Explain Concept", "Upload Document"]
)

difficulty = st.sidebar.selectbox(
    "Explanation Level",
    ["Beginner", "Intermediate", "Advanced"]
)

# LLM function
def ask_llm(prompt):
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",  # or llama3-70b-8192
        messages=[
            {"role": "system", "content": "You are an intelligent academic assistant."},
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content

# Mode 1 — Q&A
if mode == "Ask Question":
    question = st.text_area("Enter your academic question")

    if st.button("Get Answer"):
        if question.strip():
            prompt = f"Answer clearly and academically:\n{question}"
            st.write(ask_llm(prompt))

# Mode 2 — Summarize
elif mode == "Summarize Text":
    text = st.text_area("Paste long text")

    if st.button("Summarize"):
        if text.strip():
            prompt = f"Summarize this academically:\n{text}"
            st.write(ask_llm(prompt))

# Mode 3 — Explain
elif mode == "Explain Concept":
    concept = st.text_input("Enter concept")

    if st.button("Explain"):
        if concept.strip():
            prompt = f"Explain {concept} for a {difficulty} level student."
            st.write(ask_llm(prompt))

# Mode 4 — PDF Q&A
elif mode == "Upload Document":
    uploaded = st.file_uploader("Upload PDF", type="pdf")

    if uploaded:
        pdf = PdfReader(uploaded)
        text = ""

        for page in pdf.pages:
            content = page.extract_text()
            if content:
                text += content

        st.success("PDF Loaded")

        question = st.text_input("Ask question from document")

        if st.button("Ask"):
            if question.strip():
                prompt = f"Based on this document:\n{text}\nAnswer:\n{question}"
                st.write(ask_llm(prompt))