from fastapi import FastAPI, UploadFile, File
import shutil
import os

from services.image_loader import load_image
from services.clustering import cluster_colors

app = FastAPI()

UPLOAD_DIR = "uploads"

@app.post("/analyze")
async def analyze(file: UploadFile = File(...)):

    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    pixels = load_image(file_path)
    colors = cluster_colors(pixels, k=5)

    return {
        "colors": colors
    }
