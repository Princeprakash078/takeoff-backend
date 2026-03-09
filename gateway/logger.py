
from datetime import datetime

def log_request(model, prompt):
    with open("gateway.log", "a") as f:
        f.write(f"[{datetime.now()}] MODEL={model} PROMPT={prompt}\n")
