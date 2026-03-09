
from fastapi import FastAPI, UploadFile, File
from deployer import save_model, build_image, run_container
from registry import register_model, list_models

app = FastAPI()

@app.get("/")
def home():
    return {"service": "Takeoff Model Deployment Engine", "status": "running"}

@app.post("/deploy")
async def deploy_model(name: str, file: UploadFile = File(...)):

    path = save_model(name, file)

    image = build_image(name, path)

    port = run_container(image)

    register_model(name, image, port)

    return {
        "message": "model deployed",
        "model": name,
        "port": port,
        "endpoint": f"http://localhost:{port}/run"
    }

@app.get("/models")
def models():
    return list_models()
