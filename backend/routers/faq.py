from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from backend.services import faq_service

router = APIRouter(prefix="/faq", tags=["faq"])


class 질문_요청(BaseModel):
    이름: str = Field(min_length=1, max_length=50)
    이메일: str = Field(min_length=3, max_length=100)
    질문: str = Field(min_length=1, max_length=1000)
    언어: str = "ko"


@router.post("/question")
def 질문_받기(요청: 질문_요청):
    if "@" not in 요청.이메일:
        raise HTTPException(status_code=422, detail="이메일 형식이 올바르지 않습니다")
    return faq_service.질문_처리(요청.이름, 요청.이메일, 요청.질문, 요청.언어)