from sqlalchemy import Column, String, Float, DateTime, Text, JSON, Integer
from datetime import datetime
from app.database import Base


class PredictionJob(Base):
    __tablename__ = "prediction_jobs"

    id = Column(String, primary_key=True)
    filename = Column(String, nullable=False)
    image_path = Column(String, nullable=False)

    status = Column(String, default="PENDING")  # PENDING / PROCESSING / COMPLETED / FAILED

    predicted_breed = Column(String, nullable=True)
    confidence = Column(Float, nullable=True)
    top_3_predictions = Column(JSON, nullable=True)
    error_message = Column(Text, nullable=True)

    model_name = Column(String, default="GCViT-Tiny")
    model_version = Column(String, default="v1")

    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow)

    processing_started_at = Column(DateTime, nullable=True)
    completed_at = Column(DateTime, nullable=True)  

    image_hash = Column(String, nullable=True, index=True)
    cache_hit = Column(String, default="false")

    retry_count = Column(Integer, default=0)
    max_retries = Column(Integer, default=3)