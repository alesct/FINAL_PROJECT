from pydantic import BaseModel, Field


class 질문_요청(BaseModel):
    질문: str = Field(..., min_length=1, max_length=4000, description="Gemini에게 보낼 질문")
    언어: str | None = Field(
        None,
        max_length=10,
        description="답변 언어 코드 (ko, en, es, tl, id, ru). 보내지 않으면 기존처럼 언어 지시 없이 답합니다.",
    )