import numpy as np
import ollama
import chromadb

EMBED_MODEL = "nomic-embed-text"
LLM_MODEL = "llama3.2:3b"


def embed(texts, prefix):
    return ollama.embed(model=EMBED_MODEL, input=[prefix + t for t in texts])["embeddings"]


def cosine(a, b):
    a, b = np.array(a), np.array(b)
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))


# 1. Local LLM works
reply = ollama.chat(
    model=LLM_MODEL,
    messages=[{"role": "user", "content": "Say hello in one short sentence."}],
)
print("LLM:", reply["message"]["content"])

# 2. Embeddings work
texts = ["refund within 30 days", "money back policy", "shipping takes 5 days"]
vecs = embed(texts, "search_document: ")
print("Embedding size:", len(vecs[0]))
print("refund vs money back:", cosine(vecs[0], vecs[1]))
print("refund vs shipping:  ", cosine(vecs[0], vecs[2]))

# 3. Vector DB works
client = chromadb.Client()
col = client.create_collection("test")
col.add(ids=["1", "2", "3"], documents=texts, embeddings=vecs)
q = embed(["How do I get my money back?"], "search_query: ")
res = col.query(query_embeddings=q, n_results=1)
print("Best match:", res["documents"][0][0])