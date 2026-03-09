
import os
import requests
import random

REGISTRY_URL = "http://localhost:8600/models"

def auto_deploy(name, path):

    image = f"{name}_image"

    # build docker image
    os.system(f"docker build -t {image} {path}")

    # random port for container
    port = random.randint(9100, 9999)

    # run container
    os.system(f"docker run -d -p {port}:9001 {image}")

    endpoint = f"http://localhost:{port}/run"

    # register model in registry
    requests.post(REGISTRY_URL,json={
        "name": name,
        "version": "v1",
        "image": image,
        "endpoint": endpoint
    })

    return {
        "model": name,
        "endpoint": endpoint,
        "port": port
    }
