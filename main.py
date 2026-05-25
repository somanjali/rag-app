from chunker import load_text, chunk_text
from embeder import get_embedding
from generator import generate_answer
from search import search
import json
import os

text = load_text("sample.txt")
chunks = chunk_text(text)

if os.path.exists("embeddings.json"):
    with open("embeddings.json", "r") as f:
        documents = json.load(f)
    print("Loaded embeddings from cache!")
else:
    documents = []
    for chunk in chunks:
        content = get_embedding(chunk)
        documents.append({"text": chunk, "embedding": content})
    with open("embeddings.json", "w") as f:
        json.dump(documents, f)
    print(f"Stored {len(documents)} documents")

query = "When was the iPhone released?"
results = search(query, documents)
context = results[0]["text"]
answer = generate_answer(query, context)
print(f"Question: {query}")
print(f"Answer: {answer}")