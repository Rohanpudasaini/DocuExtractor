from datetime import datetime
from pathlib import Path

from fastapi import FastAPI, File, UploadFile

from files.file_service import FileService

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)
app = FastAPI(title="SocDumo", version="0.0.1")


@app.get("/")
async def home():
    return {"message": "Welcome To SocDumo"}


@app.post("/upload")
async def upload(file: UploadFile = File(...)):
    dest_path = (
        UPLOAD_DIR / file.filename
        if file.filename
        else UPLOAD_DIR / str(datetime.now())
    )
    file_service = FileService(dest_path)
    await file_service.save(file)
    return {
        "filename": file.filename,
        "content_type": file.content_type,
        "message": "file saved",
    }
