import uuid
from fastapi import UploadFile, HTTPException

from app.database import SessionLocal
from app.models import PredictionJob
from app.queue import prediction_queue
from app.tasks import process_prediction_job
from app.services.storage_service import save_upload_file


def create_prediction_job(file: UploadFile):
    job_id = str(uuid.uuid4())

    image_path, image_hash = save_upload_file(file, job_id)

    db = SessionLocal()

    try:
        job = PredictionJob(
            id=job_id,
            filename=file.filename,
            image_path=image_path,
            image_hash=image_hash,
            cache_hit="false",
            status="PENDING",
        )

        db.add(job)
        db.commit()

        prediction_queue.enqueue(process_prediction_job, job_id)

        return {
            "job_id": job_id,
            "status": "PENDING",
            "image_hash": image_hash,
        }

    finally:
        db.close()


def get_prediction_job(job_id: str):
    db = SessionLocal()

    try:
        job = db.query(PredictionJob).filter(PredictionJob.id == job_id).first()

        if not job:
            raise HTTPException(status_code=404, detail="Prediction job not found")

        processing_time_seconds = None

        if job.processing_started_at and job.completed_at:
            processing_time_seconds = (
                job.completed_at - job.processing_started_at
            ).total_seconds()

        return {
            "job_id": job.id,
            "filename": job.filename,
            "status": job.status,
            "predicted_breed": job.predicted_breed,
            "confidence": job.confidence,
            "top_3_predictions": job.top_3_predictions,
            "error_message": job.error_message,
            "model_name": job.model_name,
            "model_version": job.model_version,
            "created_at": job.created_at,
            "updated_at": job.updated_at,
            "processing_time_seconds": processing_time_seconds,
            "image_hash": job.image_hash,
            "cache_hit": job.cache_hit,
            "retry_count": job.retry_count,
            "max_retries": job.max_retries,
        }

    finally:
        db.close()