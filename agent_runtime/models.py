
class Agent:

    def __init__(self, name, description, tools):
        self.name = name
        self.description = description
        self.tools = tools

    def execute(self, task):

        result = f"Agent {self.name} executed task: {task}"

        if self.tools:
            result += f" using tools: {', '.join(self.tools)}"

        return result
