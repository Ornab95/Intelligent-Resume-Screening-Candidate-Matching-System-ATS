import os
import uuid
from fastapi import UploadFile
from app.core.config import UPLOAD_DIR

os.makedirs(UPLOAD_DIR, exist_ok=True)

def save_file(file: UploadFile):
    filename = f"{uuid.uuid4()}_{file.filename}"
    path = os.path.join(UPLOAD_DIR, filename)
    with open(path, "wb") as f:
        f.write(file.file.read())
    return path
