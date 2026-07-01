from openai import OpenAI
import numpy as np

client = OpenAI()

# 1. CHUNK
def chunk(text, size=500, overlap=50):
    arr, start = [], 0
    while start < len(text):
        arr.append(text[start:start+size])
        start += size - overlap
    return arr

# 2. EMBED
def embed(texts):
    res = client.embeddings.create(model="text-embedding-3-small", input=texts)
    return [r.embedding for r in res.data]

# 3. RETRIEVE
def retrieve(query, chunks, chunk_embs, k=3):
    
    q_emb = embed([query])[0]
    
    scores = []
    for i in range(len(chunks)):
        score = np.dot(q_emb, chunk_embs[i])
        scores.append((chunks[i], score))
    
    scores.sort(key=lambda x: x[1], reverse=True)
    return scores[:k]

# 4. GROUNDED PROMPT + GENERATE
def ask(query, document):
    chunks      = chunk(document)
    chunk_embs  = embed(chunks)
    top_k       = retrieve(query, chunks, chunk_embs)
    context     = "\n---\n".join(c for c, _ in top_k)

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": "Answer using ONLY the context below."},
            {"role": "user",   "content": f"Context:\n{context}\n\nQuestion: {query}"}
        ]
    )
    return response.choices[0].message.content

# RUN
document = "your document text here..."
query    = "your question here..."
print(ask(query, document))