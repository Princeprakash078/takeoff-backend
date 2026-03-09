
from pydantic import BaseModel

class ModelCreate(BaseModel):
    name: str
    version: str
    image: str
    endpoint: str
