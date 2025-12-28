from fastapi import APIRouter, UploadFile, File
from app.utils.file_handler import save_file

router = APIRouter()

@router.post("/upload")
def upload_resume(file: UploadFile = File(...)):
    path = save_file(file)
    return {"filename": file.filename, "path": path}
