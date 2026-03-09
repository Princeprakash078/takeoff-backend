
import os
import random
import shutil

BASE_DIR = "models"

def save_model(name, file):

    os.makedirs(BASE_DIR, exist_ok=True)

    model_path = os.path.join(BASE_DIR, name)

    os.makedirs(model_path, exist_ok=True)

    file_location = os.path.join(model_path, file.filename)

    with open(file_location, "wb") as f:
        shutil.copyfileobj(file.file, f)

    return model_path

def build_image(name, path):

    dockerfile = f'''
FROM python:3.10
WORKDIR /app
COPY . .
RUN pip install fastapi uvicorn
CMD ["uvicorn","model:app","--host","0.0.0.0","--port","9001"]
'''

    with open(os.path.join(path,"Dockerfile"),"w") as f:
        f.write(dockerfile)

    os.system(f"docker build -t {name}_image {path}")

    return f"{name}_image"

def run_container(image):

    port = random.randint(9100, 9999)

    os.system(f"docker run -d -p {port}:9001 {image}")

    return port
