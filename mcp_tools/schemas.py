
from pydantic import BaseModel

class ToolRequest(BaseModel):
    tool: str
    input: str
