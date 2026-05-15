from fastapi import FastAPI
from app.database import Base, engine
from app.api.prediction_routes import router as prediction_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="PetVision AI Platform")

app.include_router(prediction_router)