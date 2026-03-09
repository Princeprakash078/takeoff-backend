
from providers import run_openai, run_gemini, run_local_model
from config import MODEL_PROVIDERS, FALLBACK_MODEL

def route_request(model, prompt):

    provider = MODEL_PROVIDERS.get(model)

    try:

        if provider == "openai":
            return run_openai(prompt)

        if provider == "gemini":
            return run_gemini(prompt)

        if provider == "local":
            return run_local_model(prompt)

    except:
        return fallback(prompt)

    return fallback(prompt)

def fallback(prompt):
    if FALLBACK_MODEL == "gemini":
        return run_gemini(prompt)
    return {"error": "no fallback model available"}
