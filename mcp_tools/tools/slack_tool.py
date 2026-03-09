
def slack_message(message):
    return {
        "tool": "slack",
        "result": f"Sending Slack message: {message}"
    }
