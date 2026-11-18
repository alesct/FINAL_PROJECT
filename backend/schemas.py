from pydantic import BaseModel, Field


class 질문_요청(BaseModel):
    질문: str = Field(..., min_length=1, max_length=4000, description="Gemini에게 보낼 질문")