from google import genai
import os

client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

response = client.models.generate_content(
    model="models/gemini-flash-latest",
    contents="Explain what a credit score is in one line."
)

print(response.text)
