
from pydantic import BaseModel
from typing import List

class AgentCreate(BaseModel):
    name: str
    description: str
    tools: List[str] = []

class AgentTask(BaseModel):
    name: str
    task: str
