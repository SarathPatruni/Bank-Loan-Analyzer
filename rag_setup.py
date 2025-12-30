from sentence_transformers import SentenceTransformer
import chromadb

client = chromadb.PersistentClient(path="./chroma_db")
collection = client.create_collection(name="loan_policies")


model = SentenceTransformer("all-MiniLM-L6-v2")

with open("loan_policy.txt", "r") as f:
    text = f.read()

chunks = [c.strip() for c in text.split("\n") if c.strip()]



for i, chunk in enumerate(chunks):
    embedding = model.encode(chunk).tolist()
    collection.add(
        documents=[chunk],
        embeddings=[embedding],
        ids=[str(i)]
    )


