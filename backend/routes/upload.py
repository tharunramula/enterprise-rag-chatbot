from fastapi import APIRouter, UploadFile, File
import os
import shutil

from backend.ingest import ingest_documents

router = APIRouter()

UPLOAD_DIR = "backend/data"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):

    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Automatically rebuild the vector database
    ingest_documents()

    return {
        "filename": file.filename,
        "message": "File uploaded and indexed successfully"
    }