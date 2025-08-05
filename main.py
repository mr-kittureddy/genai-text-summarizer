from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os
from dotenv import load_dotenv
import requests

load_dotenv()

app = FastAPI()

# ✅ CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Model for request body
class TextIn(BaseModel):
    text: str

# ✅ Hugging Face API
HF_API_URL = "https://api-inference.huggingface.co/models/facebook/bart-large-cnn"
HF_HEADERS = {"Authorization": f"Bearer {os.getenv('HUGGINGFACE_API_KEY')}"}

@app.post("/summarize")
def summarize_text(item: TextIn):
    payload = {"inputs": item.text}
    response = requests.post(HF_API_URL, headers=HF_HEADERS, json=payload)
    result = response.json()

    # ✅ Defensive check — Hugging Face sometimes returns list or dict
    if isinstance(result, list) and 'summary_text' in result[0]:
        summary = result[0]['summary_text']
    else:
        summary = "Error: Unexpected response from Hugging Face."

    return {"summary": summary}
