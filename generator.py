import ollama

def generate_answer(query, context):
    # This formats the prompt exactly how you had it before
    prompt = f"""You are a helpful assistant. Answer the question ONLY using the context below.
If the answer is not found in the context, say exactly: "I don't have enough information in the document to answer this question."

Context: {context}

Question: {query}"""
    
    # This sends the text directly to the model running on your computer
    response = ollama.chat(
        model='gemma:2b',
        messages=[{'role': 'user', 'content': prompt}]
    )
    
    # Ollama returns a structured object; this grabs the text response
    return response.message.content