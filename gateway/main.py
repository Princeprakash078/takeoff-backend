
from fastapi import FastAPI, Request, HTTPException
from pydantic import BaseModel

from router import route_request
from analytics import track_request, get_metrics
from logger import log_request
from auth import verify_api_key
from rate_limit import check_rate_limit

app = FastAPI()

class PromptRequest(BaseModel):
    model: str
    prompt: str

@app.get("/")
def home():
    return {
        "service": "Takeoff AI Gateway",
        "status": "running"
    }

@app.post("/gateway/run")
def run_ai(request: PromptRequest, req: Request):

    verify_api_key(req)

    api_key = req.headers.get("x-api-key")

    if not check_rate_limit(api_key):
        raise HTTPException(status_code=429, detail="Rate limit exceeded")

    model = request.model
    prompt = request.prompt

    track_request(model)
    log_request(model, prompt)

    response = route_request(model, prompt)

    return response

@app.get("/gateway/metrics")
def metrics():
    return get_metrics()
