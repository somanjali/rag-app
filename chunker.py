def chunk_text(text,chunk_size=100,overlap=20):
    words=text.split()
    chunks = []
    for i in range(0, len(words),chunk_size-overlap):
        chunks.append( " ".join(words[i:i+chunk_size]))
    return chunks

def load_text(filepath):
    with open(filepath, "r") as f:
        return f.read()


