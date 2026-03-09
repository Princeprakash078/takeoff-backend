
from models import Agent

AGENTS = {}

def register_agent(agent_data):

    agent = Agent(
        name=agent_data.name,
        description=agent_data.description,
        tools=agent_data.tools
    )

    AGENTS[agent_data.name] = agent

    return {
        "message": "agent registered",
        "agent": agent_data.name
    }

def list_agents():

    result = []

    for name, agent in AGENTS.items():
        result.append({
            "name": agent.name,
            "description": agent.description,
            "tools": agent.tools
        })

    return result

def run_agent_task(task_data):

    agent = AGENTS.get(task_data.name)

    if not agent:
        return None

    output = agent.execute(task_data.task)

    return {
        "agent": agent.name,
        "task": task_data.task,
        "result": output
    }
