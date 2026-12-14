import os
from fastapi import FastAPI
from openai import OpenAI
from pydantic import BaseModel

app = FastAPI()
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.environ.get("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", ""),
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