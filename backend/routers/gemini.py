from fastapi import APIRouter, HTTPException
from google.genai import errors

from backend.schemas import 질문_요청
from backend.services import gemini_service

라우터 = APIRouter(prefix="/gemini", tags=["Gemini"])


def _클라이언트_준비():
    if gemini_service.불러왔는가():
        return
    try:
        gemini_service.클라이언트_불러오기()
    except RuntimeError as 오류:
        raise HTTPException(status_code=500, detail=str(오류))


@라우터.post("/ask")
def 질문_요청하기(요청: 질문_요청):
    질문 = 요청.질문.strip()
    if not 질문:
        raise HTTPException(status_code=400, detail="질문을 입력해 주세요.")

    _클라이언트_준비()

    try:
        return gemini_service.질문하기(질문)
    except errors.APIError as 오류:
        if 오류.code == 429:
            raise HTTPException(status_code=429, detail="요청이 너무 많습니다. 잠시 후 다시 시도해 주세요.")
        raise HTTPException(status_code=502, detail=f"Gemini 호출에 실패했습니다: {오류.message}")