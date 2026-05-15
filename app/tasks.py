from datetime import datetime
from app.database import SessionLocal
from app.models import PredictionJob
import json
from app.queue import redis_conn
from app.inference import predict_cat_breed
from app.queue import prediction_queue

def process_prediction_job(job_id: str):
    db = SessionLocal()

    try:
        job = db.query(PredictionJob).filter(PredictionJob.id == job_id).first()

        if not job:
            return

        job.status = "PROCESSING"
        job.updated_at = datetime.utcnow()
        job.processing_started_at = datetime.utcnow()
        db.commit()

        cache_key = f"prediction:{job.image_hash}"

        cached_result = redis_conn.get(cache_key)

        if cached_result:
            result = json.loads(cached_result)

            job.status = "COMPLETED"
            job.predicted_breed = result["predicted_breed"]
            job.confidence = result["confidence"]
            job.top_3_predictions = result["top_3_predictions"]
            job.model_name = result["model_name"]
            job.model_version = result["model_version"]
            job.cache_hit = "true"
            job.completed_at = datetime.utcnow()
            job.updated_at = datetime.utcnow()

            db.commit()
            return
        result = predict_cat_breed(job.image_path)
        redis_conn.setex(
            cache_key,
            60 * 60 * 24,
            json.dumps(result)
        )

        job.status = "COMPLETED"
        job.predicted_breed = result["predicted_breed"]
        job.confidence = result["confidence"]
        job.top_3_predictions = result["top_3_predictions"]
        job.model_name = result["model_name"]
        job.model_version = result["model_version"]
        job.cache_hit = "false"
        job.updated_at = datetime.utcnow()
        job.completed_at = datetime.utcnow()

        db.commit()

    except Exception as ex:
        job = db.query(PredictionJob).filter(PredictionJob.id == job_id).first()

        if job:
            job.retry_count += 1

            if job.retry_count < job.max_retries:
                job.status = "PENDING"
                job.error_message = f"Retry {job.retry_count}: {str(ex)}"

                db.commit()

                prediction_queue.enqueue(process_prediction_job, job_id)

            else:
                job.status = "FAILED"
                job.error_message = str(ex)
                job.completed_at = datetime.utcnow()

                db.commit()

    finally:
        db.close()