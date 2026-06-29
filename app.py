import streamlit as st
from pypdf import PdfReader
import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    st.error("GOOGLE_API_KEY not found in .env file")
    st.stop()

genai.configure(api_key=api_key)

model = genai.GenerativeModel("gemini-2.5-flash")

st.set_page_config(
    page_title="Industrial Knowledge Copilot",
    page_icon="🏭"
)

st.title("🏭 Industrial Knowledge Copilot")
st.write("Upload an industrial PDF and ask questions about it.")

uploaded_file = st.file_uploader(
    "Upload PDF",
    type=["pdf"]
)

if uploaded_file is not None:

    save_path = os.path.join(
        "uploaded_docs",
        uploaded_file.name
    )

    with open(save_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    st.success("PDF uploaded successfully!")

    reader = PdfReader(save_path)

    text = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    st.subheader("Extracted Text")

    st.text_area(
        "PDF Content",
        text,
        height=300
    )

    st.subheader("Ask Questions About the Document")

    question = st.text_input(
        "Enter your question here"
    )

    if question:

        with st.spinner("Thinking..."):

            prompt = f"""
You are an Industrial Knowledge Assistant.

Answer only using the information present in the document.

If the answer is not present in the document, reply:

The answer is not available in the uploaded document.

Document:
{text}

Question:
{question}
"""

            try:
                response = model.generate_content(prompt)

                st.subheader("Answer")
                st.write(response.text)

            except Exception as e:
                st.error(f"Error: {e}")