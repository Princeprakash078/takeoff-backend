
import requests

def run_local_model(prompt):
    url = "http://localhost:9001/run"

    try:
        response = requests.post(url, json={"prompt": prompt})
        return response.json()
    except:
        return {"error": "local model unavailable"}

def run_openai(prompt):
    return {
        "provider": "openai",
        "response": "OpenAI response for: " + prompt
    }

def run_gemini(prompt):
    return {
        "provider": "gemini",
        "response": "Gemini response for: " + prompt
    }
