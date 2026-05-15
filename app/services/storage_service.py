import os
import hashlib
from fastapi import UploadFile

UPLOAD_DIR = "uploads"

os.makedirs(UPLOAD_DIR, exist_ok=True)


def save_upload_file(file: UploadFile, job_id: str) -> tuple[str, str]:
    file_extension = os.path.splitext(file.filename or "")[1]
    saved_filename = f"{job_id}{file_extension}"
    image_path = os.path.join(UPLOAD_DIR, saved_filename)

    hasher = hashlib.sha256()

    with open(image_path, "wb") as buffer:
        while chunk := file.file.read(1024 * 1024):
            hasher.update(chunk)
            buffer.write(chunk)

    image_hash = hasher.hexdigest()

    return image_path, image_hash