from fastapi import APIRouter, HTTPException
from google.genai import errors

from backend.schemas import 질문_요청
from backend.services import gemini_service, rag_service

라우터 = APIRouter(prefix="/gemini", tags=["Gemini"])


def _질문_검사(요청: 질문_요청) -> str:
    질문 = 요청.질문.strip()
    if not 질문:
        raise HTTPException(status_code=400, detail="질문을 입력해 주세요.")
    return 질문


def _클라이언트_준비():
    if gemini_service.불러왔는가():
        return
    try:
        gemini_service.클라이언트_불러오기()
    except RuntimeError as 오류:
        raise HTTPException(status_code=500, detail=str(오류))


def _색인_준비():
    if rag_service.불러왔는가():
        return
    try:
        rag_service.색인_만들기()
    except RuntimeError as 오류:
        raise HTTPException(status_code=500, detail=str(오류))
    except errors.APIError as 오류:
        _gemini_오류_처리(오류)


def _gemini_오류_처리(오류: errors.APIError):
    if 오류.code == 429:
        raise HTTPException(status_code=429, detail="요청이 너무 많습니다. 잠시 후 다시 시도해 주세요.")
    raise HTTPException(status_code=502, detail=f"Gemini 호출에 실패했습니다: {오류.message}")


@라우터.post("/ask")
def 질문_요청하기(요청: 질문_요청):
    질문 = _질문_검사(요청)
    _클라이언트_준비()

    try:
        return gemini_service.질문하기(질문, gemini_service.언어_지시(요청.언어))
    except errors.APIError as 오류:
        _gemini_오류_처리(오류)


@라우터.post("/rag/search")
def 문서_검색하기(요청: 질문_요청):
    질문 = _질문_검사(요청)
    _클라이언트_준비()
    _색인_준비()

    try:
        return {"근거": rag_service.검색(질문)}
    except errors.APIError as 오류:
        _gemini_오류_처리(오류)


@라우터.post("/rag")
def 문서_기반_답변하기(요청: 질문_요청):
    질문 = _질문_검사(요청)
    _클라이언트_준비()
    _색인_준비()

    try:
        return rag_service.답변하기(질문, 요청.언어)
    except errors.APIError as 오류:
        _gemini_오류_처리(오류)