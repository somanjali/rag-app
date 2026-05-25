import numpy as np 
from embeder import get_embedding
def cosine_similarity(a,b):
    return np.dot(a,b)/(np.linalg.norm(a)*np.linalg.norm(b))
def search(query,documents,top_n=1):
    query_embedding=get_embedding(query)
    similarities=[]
    for doc in documents:
        score=cosine_similarity(query_embedding, doc["embedding"])
        similarities.append({"score":score,"text":doc["text"]})
    similarities.sort(key=lambda x: x["score"],reverse=True)
    return similarities[:top_n]

