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

# 예시 질문과 방식은 번역표의 키로 둔다. 화면에는 선택한 언어의 문장이 나온다.
예시_질문 = ["RAG_예시1", "RAG_예시2", "RAG_예시3", "RAG_예시4"]

# 상태 코드별로 백엔드의 한국어 detail 대신 보여 줄 번역 문구
오류_문구 = {400: "공통_입력오류", 422: "공통_입력오류", 429: "공통_요청과다"}

from common import 로고_표시, 공통_시작, 공통_푸터_표시
from common import 문구, 언어_선택_표시, 페이지_설정

페이지_설정("모듈5제목", layout="centered")

언어_선택_표시()

def 스타일_적용():
    if 스타일_파일.exists():
        css = 스타일_파일.read_text(encoding="utf-8")
        st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


def 굵게_변환(텍스트):
    return re.sub(r"\*\*(?=\S)(.+?)(?<=\S)\*\*", r"<b>\1</b>", 텍스트)


def 요청_보내기(주소, 질문):
    try:
        응답 = requests.post(
            주소,
            json={"질문": 질문, "언어": st.session_state["언어"]},
            timeout=요청_제한_시간,
        )
    except requests.ConnectionError:
        st.error(문구("공통_연결오류"))
        return None
    except requests.Timeout:
        st.error(문구("공통_시간초과"))
        return None

    if 응답.status_code != 200:
        if 응답.status_code in 오류_문구:
            상세 = 문구(오류_문구[응답.status_code])
        else:
            try:
                상세 = 응답.json().get("detail", 문구("공통_알수없는오류"))
            except ValueError:
                상세 = 문구("공통_알수없는오류")
        st.error(문구("RAG_요청실패", 코드=응답.status_code, 상세=상세))
        return None

    return 응답.json()


def 근거_표시(근거들):
    st.markdown(f"**{문구('RAG_참고조각')}**")
    for 순번, 조각 in enumerate(근거들, start=1):
        번호 = 조각.get("번호", 순번)
        유사도 = 조각["유사도"]
        st.progress(
            min(max(유사도, 0.0), 1.0),
            text=문구("RAG_유사도", 번호=번호, 제목=조각["제목"], 유사도=유사도),
        )
        if "내용" in 조각:
            with st.expander(문구("RAG_내용보기", 번호=번호, 문서=조각["문서"])):
                st.write(조각["내용"])


스타일_적용()

st.title(문구("모듈5제목"))
st.caption(문구("RAG_설명"))

방식 = st.radio(문구("RAG_방식"), ["RAG_답변받기", "RAG_근거검색"], format_func=문구, horizontal=True)

예시 = st.selectbox(문구("공통_예시질문"), ["공통_직접입력"] + 예시_질문, format_func=문구)
st.caption(문구("RAG_예시안내"))
기본값 = "" if 예시 == "공통_직접입력" else 문구(예시)

질문 = st.text_area(
    문구("공통_질문"),
    value=기본값,
    max_chars=최대_글자수,
    height=100,
    placeholder=문구("RAG_입력안내"),
)

if st.button(문구("RAG_실행"), type="primary", disabled=not 질문.strip()):
    if 방식 == "RAG_답변받기":
        with st.spinner(문구("RAG_답변중")):
            결과 = 요청_보내기(답변_주소, 질문.strip())
        if 결과:
            st.subheader(문구("공통_답변"))
            st.markdown(굵게_변환(결과["답변"]), unsafe_allow_html=True)
            st.caption(문구("공통_모델", 모델=결과["모델"]))
            근거_표시(결과["근거"])
    else:
        with st.spinner(문구("RAG_검색중")):
            결과 = 요청_보내기(검색_주소, 질문.strip())
        if 결과:
            근거_표시(결과["근거"])
            
            
로고_표시()
공통_푸터_표시()
공통_시작(언어_선택=False)