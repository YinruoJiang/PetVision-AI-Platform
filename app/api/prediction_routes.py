from fastapi import APIRouter, UploadFile, File

from app.services.prediction_service import (
    create_prediction_job,
    get_prediction_job,
)

router = APIRouter(prefix="/api", tags=["Predictions"])


@router.post("/predictions")
def create_prediction(file: UploadFile = File(...)):
    return create_prediction_job(file)


@router.get("/predictions/{job_id}")
def get_prediction(job_id: str):
    return get_prediction_job(job_id)

@router.get("/health")
def health_check():
    return {"status": "ok"}