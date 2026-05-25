import ollama
from dotenv import load_dotenv

load_dotenv()

def get_embedding(text):
    response = ollama.embeddings(
        model="nomic-embed-text",
        prompt=text
    )
    return response["embedding"]