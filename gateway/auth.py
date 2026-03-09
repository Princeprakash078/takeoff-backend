
from fastapi import Request, HTTPException
from config import API_KEYS

def verify_api_key(request: Request):
    key = request.headers.get("x-api-key")

    if key not in API_KEYS:
        raise HTTPException(status_code=401, detail="Invalid API key")
