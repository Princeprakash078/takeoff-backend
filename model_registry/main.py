
from fastapi import FastAPI, HTTPException
from schemas import ModelCreate
from services import register_model, get_models, get_model, delete_model

app = FastAPI(title="Takeoff Model Registry")

@app.get("/")
def home():
    return {"service": "Takeoff Model Registry", "status": "running"}

@app.post("/models")
def create_model(model: ModelCreate):
    return register_model(model)

@app.get("/models")
def list_models():
    return get_models()

@app.get("/models/{name}")
def fetch_model(name: str):
    model = get_model(name)
    if not model:
        raise HTTPException(status_code=404, detail="Model not found")
    return model

@app.delete("/models/{name}")
def remove_model(name: str):
    result = delete_model(name)
    if not result:
        raise HTTPException(status_code=404, detail="Model not found")
    return {"message": "Model deleted"}
