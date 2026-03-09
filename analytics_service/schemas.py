
from pydantic import BaseModel

class UsageEvent(BaseModel):
    user: str
    model: str
    tokens: int
    cost: float
