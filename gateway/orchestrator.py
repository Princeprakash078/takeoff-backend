
import requests

REGISTRY = "http://localhost:8600"
AGENTS = "http://localhost:8700"
TOOLS = "http://localhost:8800"

def run_request(data):

    req_type = data["type"]

    if req_type == "model":

        name = data["name"]

        models = requests.get(f"{REGISTRY}/models").json()

        for m in models:

            if m["name"] == name:

                endpoint = m["endpoint"]

                return requests.post(endpoint,json={
                    "prompt": data["input"]
                }).json()

        return {"error":"model not found"}


    if req_type == "agent":

        return requests.post(
            f"{AGENTS}/agents/run",
            json={
                "name": data["name"],
                "task": data["input"]
            }
        ).json()


    if req_type == "tool":

        return requests.post(
            f"{TOOLS}/tools/run",
            json={
                "tool": data["name"],
                "input": data["input"]
            }
        ).json()


    return {"error":"invalid request type"}
