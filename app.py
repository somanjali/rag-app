import streamlit as st
import os
import fitz  # PyMuPDF
import json
from chunker import chunk_text
from embeder import get_embedding
from search import search
from generator import generate_answer

st.title("RAG App")
st.write("Upload a document and ask questions about it!")

# Initialize session state so variables persist across page reruns
if "documents" not in st.session_state:
    st.session_state.documents = None
if "processed_file_name" not in st.session_state:
    st.session_state.processed_file_name = None

uploaded_file = st.file_uploader("Upload a document", type=["txt", "pdf"])

if uploaded_file is not None:
    # Only process the file if it hasn't been processed already
    if st.session_state.processed_file_name != uploaded_file.name:
        with st.spinner("Processing document..."):
            if uploaded_file.name.endswith(".pdf"):
                pdf_bytes = uploaded_file.read()
                doc = fitz.open(stream=pdf_bytes, filetype="pdf")
                text = ""
                for page in doc:
                    text += page.get_text()
            else:
                text = uploaded_file.read().decode("utf-8", errors="ignore")
            
            chunks = chunk_text(text)
            documents = []
            
            for chunk in chunks:
                content = get_embedding(chunk)
                documents.append({"text": chunk, "embedding": content})
            
            # Save to session state instead of constantly wiping a local JSON file
            st.session_state.documents = documents
            st.session_state.processed_file_name = uploaded_file.name
            st.success("Document processed!")

    # Show the QA interface only if the document is successfully held in memory
    if st.session_state.documents is not None:
        query = st.text_input("Your question:")
        if st.button("Ask"):
            if query:
                with st.spinner("Thinking..."):
                    # Use the stored documents from session state
                    results = search(query, st.session_state.documents)
                    
                    # Fix potential syntax indexing depending on how your search file returns items
                    # If results is a list of dictionaries, use results[0]["text"]
                    try:
                        context = results[0]["text"]
                    except (KeyError, TypeError):
                        context = results[0] # Fallback if search returns text blocks directly
                    
                    answer = generate_answer(query, context)
                    
                    st.write("**Answer:**")
                    st.write(answer)
            else:
                st.warning("Please enter a question first.")