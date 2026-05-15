PetVision AI Platform

A production-style AI inference platform for cat breed recognition using FastAPI, Redis Queue, PostgreSQL, Docker, and GCViT deep learning models.

PetVision AI Platform supports asynchronous image processing, background inference workers, prediction caching, job status tracking, and model versioning for scalable AI serving workflows.

Features
Asynchronous AI inference pipeline
FastAPI-based REST API
Redis Queue background processing
GCViT-Tiny cat breed classification model
PostgreSQL job persistence
Redis prediction caching
Dockerized multi-service deployment
Image hash deduplication
Prediction latency tracking
Model versioning support
Background worker architecture
Swagger/OpenAPI documentation
Architecture
                +-------------------+
                |     Client UI     |
                +-------------------+
                          |
                          v
                +-------------------+
                |    FastAPI API    |
                | Upload / Results  |
                +-------------------+
                          |
                          v
                +-------------------+
                |    Redis Queue    |
                +-------------------+
                          |
                          v
                +-------------------+
                |   Worker Service  |
                |   GCViT Inference |
                +-------------------+
                    |           |
                    |           |
                    v           v
          +----------------+   +----------------+
          | PostgreSQL DB  |   |  Redis Cache   |
          | Job Tracking   |   | Cached Results |
          +----------------+   +----------------+

## Layered Backend Architecture

PetVision AI Platform follows a layered backend architecture for better scalability and maintainability.

- API Layer  
  Handles HTTP requests and routing using FastAPI.

- Service Layer  
  Encapsulates prediction workflow logic, job creation, and response formatting.

- Storage Layer  
  Handles image persistence and SHA256 image hashing.

- Queue Layer  
  Uses Redis Queue (RQ) for asynchronous background processing.

- Worker Layer  
  Executes AI inference tasks independently from the API server.

- Inference Layer  
  Loads and runs GCViT deep learning models using PyTorch.

- Persistence Layer  
  Stores prediction jobs and metadata in PostgreSQL.

- Cache Layer  
  Uses Redis caching to avoid repeated inference on identical images.

## Fault Tolerance & Retry Handling

PetVision AI Platform supports automatic retry handling for failed inference jobs.

If inference fails due to transient worker or model issues:

1. The retry counter is incremented
2. The job is automatically requeued
3. The worker retries inference up to the configured retry limit
4. Jobs exceeding the retry limit are marked as FAILED

This improves reliability and resilience for asynchronous AI workloads.

Async Inference Workflow
1. Client uploads image
2. API stores image locally
3. Prediction job created in PostgreSQL
4. Job pushed into Redis Queue
5. Background worker processes image
6. GCViT model performs inference
7. Results stored in PostgreSQL
8. Prediction cached in Redis
9. Client retrieves prediction result
Tech Stack
Component	Technology
API Framework	FastAPI
AI Framework	PyTorch
Model	GCViT-Tiny
Queue	Redis Queue (RQ)
Database	PostgreSQL
Cache	Redis
Containerization	Docker Compose
ORM	SQLAlchemy
Image Processing	Pillow
Model Library	timm
Supported Cat Breeds
Abyssinian
Bengal
Birman
Bombay
British Shorthair
Egyptian Mau
Maine Coon
Persian
Ragdoll
Russian Blue
Siamese
Sphynx
API Endpoints
Upload Prediction Request
POST /api/predictions

Uploads a cat image and creates an asynchronous prediction job.

Example Response
{
  "job_id": "28277f2c-f456-4176-b661-c270aadfeeb0",
  "status": "PENDING"
}
Get Prediction Result
GET /api/predictions/{job_id}

Retrieves prediction status and inference results.

Example Response
{
  "job_id": "28277f2c-f456-4176-b661-c270aadfeeb0",
  "filename": "2.webp",
  "status": "COMPLETED",
  "predicted_breed": "Abyssinian",
  "confidence": 0.9996,
  "top_3_predictions": [
    {
      "breed": "Abyssinian",
      "confidence": 0.9996
    },
    {
      "breed": "Bengal",
      "confidence": 0.0002
    },
    {
      "breed": "Maine_Coon",
      "confidence": 0.0000
    }
  ],
  "cache_hit": "true",
  "processing_time_seconds": 0.004546,
  "model_name": "GCViT-Tiny",
  "model_version": "oxford-12-breed-v1"
}
Running Locally
Start Docker Services
docker compose up --build

This starts:

PostgreSQL
Redis
FastAPI API
Background Worker
Swagger API Documentation

After startup:

http://localhost:8000/docs
Project Structure
app/
├── api/
├── services/
├── database.py
├── inference.py
├── main.py
├── models.py
├── queue.py
├── tasks.py
├── worker.py
└── uploads/

models/
└── best_gcvit_tiny_oxford_12_breed.pth

docker-compose.yml
Dockerfile
requirements.txt
Redis Cache Optimization

PetVision AI Platform uses SHA256 image hashing and Redis caching to avoid repeated model inference for identical images.

Repeated uploads of the same image return cached predictions with significantly reduced latency.

Future Improvements
S3 / Azure Blob Storage integration
Kubernetes deployment
GPU inference containers
Retry queue and dead-letter queue
Prometheus and Grafana monitoring
CI/CD pipeline
Multi-model support
Batch inference processing
Authentication and rate limiting
Frontend dashboard
License

MIT License