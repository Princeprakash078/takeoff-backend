
from fastapi import FastAPI
from schemas import UsageEvent
from services import track_usage, get_stats, get_logs

app = FastAPI(title="Takeoff Analytics & Governance")

@app.get("/")
def home():
    return {"service": "Takeoff Analytics", "status": "running"}

@app.post("/usage")
def usage(event: UsageEvent):
    return track_usage(event)

@app.get("/stats")
def stats():
    return get_stats()

@app.get("/logs")
def logs():
    return get_logs()
