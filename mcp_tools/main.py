
from fastapi import FastAPI, HTTPException
from schemas import ToolRequest
from services import list_tools, run_tool

app = FastAPI(title="Takeoff MCP Tool System")

@app.get("/")
def home():
    return {"service": "Takeoff MCP Tool System", "status": "running"}

@app.get("/tools")
def tools():
    return list_tools()

@app.post("/tools/run")
def execute_tool(req: ToolRequest):
    result = run_tool(req.tool, req.input)
    if not result:
        raise HTTPException(status_code=404, detail="Tool not found")
    return result
