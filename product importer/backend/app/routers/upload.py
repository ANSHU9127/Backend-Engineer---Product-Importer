
from fastapi import APIRouter, UploadFile
from app.tasks.importer_task import import_csv
import os

router = APIRouter(prefix="/upload", tags=["Upload"])

@router.post("/")
def upload_file(file: UploadFile):
    path = f"uploads/{file.filename}"
    os.makedirs("uploads", exist_ok=True)
    with open(path, "wb") as f:
        f.write(file.file.read())
    task = import_csv.delay(path)
    return {"task_id": task.id}
