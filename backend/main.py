from contextlib import asynccontextmanager

from fastapi import FastAPI

from backend.routers import cnn, gemini, yolo, data_ml
from backend.services import cnn_service, yolo_service

from backend.routers import faq

@asynccontextmanager
async def 수명_관리(앱: FastAPI):
    cnn_service.모델_불러오기()
    yolo_service.모델_불러오기()
    yield


app = FastAPI(title="학기 프로젝트", lifespan=수명_관리)

app.include_router(cnn.라우터)
app.include_router(gemini.라우터)
app.include_router(yolo.라우터)
app.include_router(data_ml.router)
app.include_router(faq.router)