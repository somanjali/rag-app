# RAG App — Document Q&A System

Upload any PDF or text file and ask questions about it. The app finds the most relevant parts of your document and generates accurate answers using a local AI model.

## What it does

Most AI chatbots answer from their training data. This app answers **only from your document** — if the answer isn't there, it says so instead of making something up.

## How it works

1. **Document loading** — reads uploaded PDF or text files and extracts all content
2. **Chunking** — splits the text into overlapping 500-word chunks so context isn't lost at boundaries
3. **Embedding** — converts each chunk into a vector using Ollama's nomic-embed-text embedding model"
4. **Caching** — stores embeddings locally so re-running the app doesn't waste API calls
5. **Search** — converts the user's question into a vector and finds the most relevant chunks using cosine similarity, implemented from scratch with NumPy
6. **Generation** — passes the top 5 retrieved chunks to a local Ollama model (Gemma 2B) with a strict prompt that prevents hallucination
7. **UI** — Streamlit interface with session state so documents don't re-process on every interaction

## Tech stack

- Python, Streamlit
- Ollama with nomic-embed-text (embeddings)
- Ollama with Gemma 2B (local generation — no API cost)
- NumPy (cosine similarity)
- PyMuPDF / PyPDF2 (PDF extraction)

## Key design decisions

**Local model for generation** — switched from Gemini API to Ollama for the generation step. This eliminates per-query API costs and rate limit issues while keeping the app fully functional offline after setup.

**Embedding caching** — embeddings are stored in `embeddings.json` after first run. Re-uploading the same document skips the embedding step entirely, saving both time and API quota.

**Strict prompt engineering** — the LLM is explicitly instructed to answer only from provided context and return a specific message when the answer isn't found. This prevents hallucination, a critical requirement for document Q&A systems.

**Manual cosine similarity** — implemented retrieval scoring from scratch using NumPy instead of using a vector database. This makes the retrieval logic fully transparent and understandable.

## Limitations and future improvements

- Current model (Gemma 2B) struggles with questions requiring synthesis across multiple document sections — a larger model like Llama 3 8B would significantly improve accuracy
- Adding exponential backoff for API rate limit handling
- Replacing flat cosine search with FAISS or ChromaDB for faster retrieval on large documents
- Multi-document support

## Setup

```bash
git clone https://github.com/somanjali/rag-app
cd rag-app
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```
Requires Ollama installed locally with these two models pulled:
ollama pull gemma:2b
ollama pull nomic-embed-text
