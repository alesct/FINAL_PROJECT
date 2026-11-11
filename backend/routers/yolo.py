import io

from fastapi import APIRouter, File, HTTPException, Query, UploadFile
from PIL import Image, UnidentifiedImageError

from backend.services import yolo_service

라우터 = APIRouter(prefix="/yolo", tags=["YOLO"])

최대_크기 = 10 * 1024 * 1024


def _이미지_열기(바이트: bytes) -> Image.Image:
    try:
        이미지 = Image.open(io.BytesIO(바이트))
        이미지.load()
    except (UnidentifiedImageError, OSError, Image.DecompressionBombError):
        raise HTTPException(
            status_code=400,
            detail="이미지 파일을 읽을 수 없습니다. JPG, PNG, WEBP 파일인지 확인해 주세요.",
        )
    return 이미지


@라우터.post("/predict")
def 탐지_요청(
    파일: UploadFile = File(..., alias="file"),
    신뢰도: float = Query(yolo_service.기본_신뢰도, ge=0.05, le=0.95, alias="conf"),
):
    바이트 = 파일.file.read(최대_크기 + 1)
    if not 바이트:
        raise HTTPException(status_code=400, detail="빈 파일입니다.")
    if len(바이트) > 최대_크기:
        raise HTTPException(status_code=413, detail="파일이 너무 큽니다. 10MB 이하만 올릴 수 있습니다.")

    이미지 = _이미지_열기(바이트)

    if not yolo_service.불러왔는가():
        yolo_service.모델_불러오기()

    return yolo_service.예측(이미지, 신뢰도)