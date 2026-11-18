from pathlib import Path

import numpy as np

from backend.services import gemini_service

문서_폴더 = Path(__file__).resolve().parents[2] / "data" / "rag_docs"
상위_개수 = 3
묶음_크기 = 50

시스템_지시 = (
    "당신은 '학기 프로젝트' 웹 앱의 도우미입니다. "
    "반드시 아래에 주어진 참고 자료의 내용만 사용해서 한국어 존댓말로 답하세요. "
    "참고 자료에 답이 없으면 추측하지 말고 '문서에서 해당 정보를 찾을 수 없습니다.'라고만 답하세요. "
    "답변 마지막에 참고한 자료 번호를 [1], [2]처럼 표시하세요."
)

_상태 = {}


def _문서_조각내기(경로: Path) -> list[dict]:
    문서_제목 = 경로.stem
    구역들 = []

    for 줄 in 경로.read_text(encoding="utf-8-sig").splitlines():
        if 줄.startswith("# "):
            문서_제목 = 줄[2:].strip()
        elif 줄.startswith("## "):
            구역들.append((줄[3:].strip(), []))
        elif 구역들:
            구역들[-1][1].append(줄)

    조각들 = []
    for 소제목, 줄들 in 구역들:
        본문 = "\n".join(줄들).strip()
        if 본문:
            조각들.append({
                "문서": 경로.name,
                "제목": f"{문서_제목} > {소제목}",
                "내용": 본문,
            })
    return 조각들


def 색인_만들기():
    if _상태:
        return

    gemini_service.클라이언트_불러오기()

    파일들 = sorted(문서_폴더.glob("*.md"))
    if not 파일들:
        raise RuntimeError(f"RAG 문서를 찾을 수 없습니다: {문서_폴더}")

    조각들 = [조각 for 파일 in 파일들 for 조각 in _문서_조각내기(파일)]
    if not 조각들:
        raise RuntimeError("RAG 문서에 '## ' 소제목으로 나뉜 내용이 없습니다.")

    벡터들 = []
    for 시작 in range(0, len(조각들), 묶음_크기):
        묶음 = 조각들[시작:시작 + 묶음_크기]
        문장들 = [f"{조각['제목']}\n{조각['내용']}" for 조각 in 묶음]
        벡터들.extend(gemini_service.임베딩하기(문장들, "RETRIEVAL_DOCUMENT"))

    행렬 = np.array(벡터들, dtype=np.float32)
    행렬 /= np.linalg.norm(행렬, axis=1, keepdims=True)

    _상태["조각들"] = 조각들
    _상태["행렬"] = 행렬


def 불러왔는가():
    return bool(_상태)


def 검색(질문: str, 개수: int = 상위_개수) -> list[dict]:
    if not _상태:
        raise RuntimeError("RAG 색인이 아직 없습니다. 색인_만들기()를 먼저 호출하세요.")

    질문_벡터 = np.array(gemini_service.임베딩하기([질문], "RETRIEVAL_QUERY")[0], dtype=np.float32)
    질문_벡터 /= np.linalg.norm(질문_벡터)

    점수들 = _상태["행렬"] @ 질문_벡터
    순서 = np.argsort(점수들)[::-1][:개수]

    return [{**_상태["조각들"][번호], "유사도": float(점수들[번호])} for 번호 in 순서]


def 답변하기(질문: str) -> dict:
    근거들 = 검색(질문)

    참고_자료 = "\n\n".join(
        f"[{번호}] {조각['제목']}\n{조각['내용']}" for 번호, 조각 in enumerate(근거들, start=1)
    )
    프롬프트 = f"참고 자료:\n{참고_자료}\n\n질문: {질문}"

    결과 = gemini_service.질문하기(프롬프트, 시스템_지시)

    return {
        "답변": 결과["답변"],
        "모델": 결과["모델"],
        "근거": [
            {"번호": 번호, "문서": 조각["문서"], "제목": 조각["제목"], "유사도": 조각["유사도"]}
            for 번호, 조각 in enumerate(근거들, start=1)
        ],
    }