
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Prompt(BaseModel):
    prompt: str

@app.post("/run")
def run(prompt: Prompt):

    return {
        "result": "AI model response: " + prompt.prompt
    }
