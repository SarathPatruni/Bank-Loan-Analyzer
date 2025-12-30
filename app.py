from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd
from config import model_name
import logging
from rag_explain import explain
# 🔥 NEW IMPORTS FOR FRONTEND
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

app = FastAPI()

# 🔥 MOUNT STATIC FILES
app.mount("/static", StaticFiles(directory="static"), name="static")

# Load model once
model = joblib.load(model_name)

logging.basicConfig(
    filename="predictions.log",
    level=logging.INFO,
    format="%(asctime)s | %(message)s"
)

class Loan(BaseModel):
    Age: int
    Income: int
    CreditScore: int
    LoanAmount: int
    Employment: str

# 🔥 SERVE THE FRONTEND AT ROOT URL
@app.get("/")
def read_root():
    return FileResponse('static/index.html')

@app.post("/predict")
def predict(data: Loan):
    df = pd.DataFrame([data.dict()])
    decision = int(model.predict(df)[0])

    # Call RAG + Gemini
    explanation = explain(decision, data.dict())

    logging.info(f"INPUT={data.dict()} | PRED={decision} | EXPLANATION={explanation}")

    return {
        "approved": decision,
        "explanation": explanation
    }