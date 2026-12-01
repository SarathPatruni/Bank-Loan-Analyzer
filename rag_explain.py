import os
from dotenv import load_dotenv
load_dotenv("key.env")
from google import genai
from google.genai import errors as genai_errors
from sentence_transformers import SentenceTransformer
import chromadb


# Vector DB
db = chromadb.PersistentClient(path="./chroma_db")
collection = db.get_collection("loan_policies")

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))


# Embedding model
embed_model = SentenceTransformer("all-MiniLM-L6-v2")



def explain(decision, customer_data):
    # Ask: what policy is relevant?
    query = f"Why was a loan { 'approved' if decision==1 else 'rejected' } for this profile: {customer_data}"
    q_emb = embed_model.encode(query).tolist()

    results = collection.query(
        query_embeddings=[q_emb],
        n_results=3
    )

    context = "\n".join(results["documents"][0])

    prompt = f"""
You are a bank AI assistant.

Bank policies:
{context}

Customer data:
{customer_data}

Model decision:
Loan {"APPROVED" if decision==1 else "REJECTED"}

Explain the decision clearly using the bank policies.
"""

    try:
        response = client.models.generate_content(
            model="models/gemini-flash-latest",
            contents=prompt
        )
        if getattr(response, "text", None):
            return response.text
    except genai_errors.APIError:
        pass

    decision_text = "approved" if decision == 1 else "rejected"
    return (
        f"The loan was {decision_text} based on the model's assessment of the "
        f"customer profile. Relevant policy guidance: {context} "
        "An AI-generated detailed explanation is temporarily unavailable."
    )