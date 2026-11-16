import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

기본_모델 = "gemini-3.6-flash"
기본_임베딩_모델 = "gemini-embedding-001"

_상태 = {}


def 클라이언트_불러오기():
    if _상태:
        return
    키 = os.getenv("GEMINI_API_KEY")
    if not 키:
        raise RuntimeError("GEMINI_API_KEY가 설정되지 않았습니다. .env 파일을 확인하세요.")
    _상태["클라이언트"] = genai.Client(api_key=키)
    _상태["모델"] = os.getenv("GEMINI_MODEL", 기본_모델)
    _상태["임베딩_모델"] = os.getenv("GEMINI_EMBED_MODEL", 기본_임베딩_모델)


def 불러왔는가():
    return bool(_상태)


def 질문하기(질문: str, 시스템_지시: str | None = None) -> dict:
    if not _상태:
        raise RuntimeError("Gemini 클라이언트가 아직 준비되지 않았습니다. 클라이언트_불러오기()를 먼저 호출하세요.")

    설정 = types.GenerateContentConfig(system_instruction=시스템_지시) if 시스템_지시 else None

    응답 = _상태["클라이언트"].models.generate_content(
        model=_상태["모델"],
        contents=질문,
        config=설정,
    )

    return {
        "답변": 응답.text or "",
        "모델": _상태["모델"],
    }


def 임베딩하기(문장들: list[str], 작업_유형: str) -> list[list[float]]:
    if not _상태:
        raise RuntimeError("Gemini 클라이언트가 아직 준비되지 않았습니다. 클라이언트_불러오기()를 먼저 호출하세요.")

    결과 = _상태["클라이언트"].models.embed_content(
        model=_상태["임베딩_모델"],
        contents=문장들,
        config=types.EmbedContentConfig(task_type=작업_유형),
    )

    return [임베딩.values for 임베딩 in 결과.embeddings]