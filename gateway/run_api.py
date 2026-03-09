
from fastapi import APIRouter
from pydantic import BaseModel
from orchestrator import run_request

router = APIRouter()

class GatewayRequest(BaseModel):
    type: str
    name: str
    input: str

@router.post("/run")
def run_ai(req: GatewayRequest):
    return run_request(req.dict())
