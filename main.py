from datetime import datetime
from pathlib import Path

from fastapi import FastAPI, File, UploadFile

from files import ServiceFactory

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)
app = FastAPI(title="DocuExtractor", version="0.0.1")


@app.get("/")
async def home():
    return {"message": "Welcome To DocuExtractor"}


@app.post("/upload")
async def upload(file: UploadFile = File(...)):
    dest_path = (
        UPLOAD_DIR / file.filename
        if file.filename
        else UPLOAD_DIR / str(datetime.now())
    )
    file_service = ServiceFactory("pdf", dest_path)
    file_instance = file_service.get_instance()
    await file_instance.save(file)
    parsed_text = await file_instance.parse_file()
    return {
        "filename": file.filename,
        "content_type": file.content_type,
        "message": "file saved",
        "file_content": parsed_text,
    }
