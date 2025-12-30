from sentence_transformers import SentenceTransformer
import chromadb


model = SentenceTransformer("all-MiniLM-L6-v2")

client = chromadb.PersistentClient(path="./chroma_db")
collection = client.get_collection(name="loan_policies")


def get_relevant_policy(question):

    query_embedding = model.encode(question).tolist()

    # Search in vector DB
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=2
    )

    return results["documents"][0]


question = "Why was the loan rejected?"
policies = get_relevant_policy(question)
# print("Available collections:", client.list_collections())

# print("Question:", question)
# print("Relevant policy:")l
# for p in policies:
#     print("-", p)
