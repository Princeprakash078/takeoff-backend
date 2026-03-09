
from fastapi import FastAPI, HTTPException
from schemas import AgentCreate, AgentTask
from services import register_agent, list_agents, run_agent_task

app = FastAPI(title="Takeoff Agent Runtime")

@app.get("/")
def home():
    return {"service": "Takeoff Agent Runtime", "status": "running"}

@app.post("/agents")
def create_agent(agent: AgentCreate):
    return register_agent(agent)

@app.get("/agents")
def get_agents():
    return list_agents()

@app.post("/agents/run")
def run_task(task: AgentTask):
    result = run_agent_task(task)
    if not result:
        raise HTTPException(status_code=404, detail="Agent not found")
    return result
