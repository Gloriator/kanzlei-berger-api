import os
from fastapi import FastAPI
from openai import OpenAI
from pydantic import BaseModel

app = FastAPI()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.environ.get("OPENROUTER_API_KEY", ""),
)


class Frage(BaseModel):
  frage: str


@app.get("/")
def status():
  return {"status": "Kanzlei-Berger-API laeuft"}


@app.post("/frage")
def beantworte(frage: Frage):
  response = client.chat.completions.create(
      model="liquid/lfm-3-1.7b:free",
      messages=[{"role": "user", "content": frage.frage}],
  )
  return {"antwort": response.choices[0].message.content}
