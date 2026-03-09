
MODEL_REGISTRY = {}

def register_model(name, image, port):

    MODEL_REGISTRY[name] = {
        "image": image,
        "port": port,
        "endpoint": f"http://localhost:{port}/run"
    }

def list_models():
    return MODEL_REGISTRY
