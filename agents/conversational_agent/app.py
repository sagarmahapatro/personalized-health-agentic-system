from fastapi import FastAPI
from pydantic import BaseModel
import openai

app = FastAPI()

openai.api_key = "YOUR_OPENAI_KEY"

class UserMessage(BaseModel):
    message: str

def extract_symptoms(text):
    prompt = f"Extract symptoms from the text and return a JSON list only.\nText: {text}"
    completion = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return completion.choices[0].message['content']

@app.post("/extract")
def extract(user: UserMessage):
    symptoms = extract_symptoms(user.message)
    return {"symptoms": symptoms}
