
from tools.github_tool import github_search
from tools.slack_tool import slack_message
from tools.database_tool import database_query

TOOLS = {
    "github": github_search,
    "slack": slack_message,
    "database": database_query
}

def list_tools():
    return {"available_tools": list(TOOLS.keys())}

def run_tool(name, input_data):
    tool = TOOLS.get(name)
    if not tool:
        return None
    return tool(input_data)
