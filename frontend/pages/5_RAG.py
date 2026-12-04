import os
import re
from pathlib import Path

import requests
import streamlit as st

백엔드_주소 = os.getenv("BACKEND_URL", "http://localhost:8000")
답변_주소 = f"{백엔드_주소}/gemini/rag"
검색_주소 = f"{백엔드_주소}/gemini/rag/search"
스타일_파일 = Path(__file__).resolve().parents[1] / "assets" / "style.css"
요청_제한_시간 = 60
최대_글자수 = 4000

예시_질문 = [
    "CNN이 '불확실'이라고 나오는 건 언제야?",
    "CNN과 YOLO는 뭐가 달라?",
    "RAG 도우미는 어떻게 답을 찾아?",
    "오늘 서울 날씨 어때?",
]

st.set_page_config(page_title="RAG 검색", layout="centered")

from common import 로고_표시, 공통_시작, 공통_푸터_표시

def 스타일_적용():
    if 스타일_파일.exists():
        css = 스타일_파일.read_text(encoding="utf-8")
        st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


def 굵게_변환(텍스트):
    return re.sub(r"\*\*(?=\S)(.+?)(?<=\S)\*\*", r"<b>\1</b>", 텍스트)


def 요청_보내기(주소, 질문):
    try:
        응답 = requests.post(주소, json={"질문": 질문}, timeout=요청_제한_시간)
    except requests.ConnectionError:
        st.error("백엔드 서버에 연결할 수 없습니다. 서버가 켜져 있는지 확인해 주세요.")
        return None
    except requests.Timeout:
        st.error("서버 응답이 너무 오래 걸립니다. 잠시 후 다시 시도해 주세요.")
        return None

    if 응답.status_code != 200:
        try:
            상세 = 응답.json().get("detail", "알 수 없는 오류")
        except ValueError:
            상세 = "알 수 없는 오류"
        st.error(f"요청에 실패했습니다 ({응답.status_code}): {상세}")
        return None

    return 응답.json()


def 근거_표시(근거들):
    st.markdown("**참고한 문서 조각**")
    for 순번, 조각 in enumerate(근거들, start=1):
        번호 = 조각.get("번호", 순번)
        유사도 = 조각["유사도"]
        st.progress(
            min(max(유사도, 0.0), 1.0),
            text=f"[{번호}] {조각['제목']} · 유사도 {유사도:.3f}",
        )
        if "내용" in 조각:
            with st.expander(f"[{번호}] 내용 보기 ({조각['문서']})"):
                st.write(조각["내용"])


스타일_적용()
공통_시작(언어_선택=False, 야간_선택=True)

st.title("RAG 검색")
st.caption("앱 설명 문서에서 관련 내용을 찾아, 그 근거를 바탕으로 Gemini가 답합니다.")

방식 = st.radio("방식", ["답변 받기", "근거만 검색"], horizontal=True)

예시 = st.selectbox("예시 질문 (선택 사항)", ["직접 입력"] + 예시_질문)
st.caption("마지막 예시는 문서에 없는 질문입니다. 도우미가 답을 지어내지 않는지 확인할 수 있습니다.")
기본값 = "" if 예시 == "직접 입력" else 예시

질문 = st.text_area(
    "질문",
    value=기본값,
    max_chars=최대_글자수,
    height=100,
    placeholder="이 앱에 대해 궁금한 것을 입력해 주세요.",
)

if st.button("실행", type="primary", disabled=not 질문.strip()):
    if 방식 == "답변 받기":
        with st.spinner("문서를 검색하고 답변을 만드는 중입니다..."):
            결과 = 요청_보내기(답변_주소, 질문.strip())
        if 결과:
            st.subheader("답변")
            st.markdown(굵게_변환(결과["답변"]), unsafe_allow_html=True)
            st.caption(f"모델: {결과['모델']}")
            근거_표시(결과["근거"])
    else:
        with st.spinner("관련 문서 조각을 찾는 중입니다..."):
            결과 = 요청_보내기(검색_주소, 질문.strip())
        if 결과:
            근거_표시(결과["근거"])
            
            
로고_표시()
공통_푸터_표시()