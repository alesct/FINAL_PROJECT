import os
import re
from pathlib import Path

import requests
import streamlit as st

백엔드_주소 = os.getenv("BACKEND_URL", "http://localhost:8000")
질문_주소 = f"{백엔드_주소}/gemini/ask"
스타일_파일 = Path(__file__).resolve().parents[1] / "assets" / "style.css"
요청_제한_시간 = 60
최대_글자수 = 4000

예시_질문 = [
    "FastAPI와 Streamlit의 차이를 한 문단으로 설명해 줘.",
    "CNN이 이미지를 분류하는 원리를 쉽게 설명해 줘.",
    "임베딩이 뭔지 비유를 들어 설명해 줘.",
]

st.set_page_config(page_title="Gemini 웹훅", layout="centered")

from common import 로고_표시
from common import 공통_시작

공통_시작(언어_선택=False)

def 스타일_적용():
    if 스타일_파일.exists():
        css = 스타일_파일.read_text(encoding="utf-8")
        st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


def 굵게_변환(텍스트):
    return re.sub(r"\*\*(?=\S)(.+?)(?<=\S)\*\*", r"<b>\1</b>", 텍스트)


def 질문_보내기(질문):
    try:
        응답 = requests.post(질문_주소, json={"질문": 질문}, timeout=요청_제한_시간)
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
        st.error(f"답변을 받지 못했습니다 ({응답.status_code}): {상세}")
        return None

    return 응답.json()


스타일_적용()

st.title("Gemini 웹훅")
st.caption("질문을 FastAPI 백엔드로 보내면 Gemini가 답을 돌려줍니다.")

예시 = st.selectbox("예시 질문 (선택 사항)", ["직접 입력"] + 예시_질문)
기본값 = "" if 예시 == "직접 입력" else 예시

질문 = st.text_area(
    "질문",
    value=기본값,
    max_chars=최대_글자수,
    height=120,
    placeholder="궁금한 것을 입력해 주세요.",
)

if st.button("질문 보내기", type="primary", disabled=not 질문.strip()):
    with st.spinner("Gemini가 답변을 만드는 중입니다..."):
        결과 = 질문_보내기(질문.strip())
    if 결과:
        st.subheader("답변")
        st.markdown(굵게_변환(결과["답변"]), unsafe_allow_html=True)
        st.caption(f"모델: {결과['모델']}")
        
로고_표시()

공통_시작(언어_선택=False)