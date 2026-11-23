import base64
from pathlib import Path

import streamlit as st

from translation import 번역표, 언어_순서, 언어_이름

에셋_폴더 = Path(__file__).resolve().parent / "assets"
로고_파일 = 에셋_폴더 / "kbulogo.png"
테마_파일 = 에셋_폴더 / "theme.css"
글꼴_가져오기 = "@import url('https://fonts.googleapis.com/css2?family=Gowun+Batang:wght@400;700&family=Gowun+Dodum&display=swap');"

팔레트 = {
    "낮": {
        "--하늘-위": "#7EC3E6",
        "--하늘-아래": "#F3F8E8",
        "--구름": "rgba(255,255,255,0.92)",
        "--별": "transparent",
        "--언덕-1": "#9CCB86",
        "--언덕-2": "#6FB07A",
        "--글자": "#1F3D3A",
        "--흐린글자": "#4F6B67",
        "--카드": "#FFFDF5",
        "--선": "rgba(31,61,58,0.18)",
        "--강조": "#F28E2B",
        "--흐름-배경": "#1F4B43",
        "--흐름-글자": "#FFFDF5",
        "--바닥글-배경": "#FFF6DC",
    },
    "밤": {
        "--하늘-위": "#0F1B3D",
        "--하늘-아래": "#2B3A67",
        "--구름": "rgba(150,160,220,0.22)",
        "--별": "rgba(255,248,220,0.95)",
        "--언덕-1": "#1E3B4A",
        "--언덕-2": "#162C3A",
        "--글자": "#EEF1FA",
        "--흐린글자": "#B6BFD9",
        "--카드": "#1C2748",
        "--선": "rgba(238,241,250,0.2)",
        "--강조": "#F6B25C",
        "--흐름-배경": "#0B1430",
        "--흐름-글자": "#EEF1FA",
        "--바닥글-배경": "#18223F",
    },
}


def 상태_준비():
    if "언어" not in st.session_state:
        요청_언어 = st.query_params.get("lang", "ko")
        st.session_state["언어"] = 요청_언어 if 요청_언어 in 언어_순서 else "ko"
    if "야간" not in st.session_state:
        st.session_state["야간"] = st.query_params.get("night", "0") == "1"


def 문구(키):
    위치 = 언어_순서.index(st.session_state.get("언어", "ko"))
    return 번역표[키][위치]


def 로고_html():
    if 로고_파일.exists():
        확장자 = 로고_파일.suffix.lower().lstrip(".")
        형식 = "jpeg" if 확장자 == "jpg" else 확장자
        데이터 = base64.b64encode(로고_파일.read_bytes()).decode("ascii")
        return f'<img src="data:image/{형식};base64,{데이터}" alt="경복대학교">'
    return '<span class="로고-글자">경복대학교</span>'


def 로고_표시():
    주소 = f"/?lang={st.session_state['언어']}&amp;night={int(st.session_state['야간'])}"
    st.markdown(
        f'<a class="고정-로고" href="{주소}" target="_self" title="Home">{로고_html()}</a>',
        unsafe_allow_html=True,
    )


def 도구_표시(언어_선택):
    if 언어_선택:
        _, 야간_열, 언어_열 = st.columns([6, 2, 2])
        with 언어_열:
            선택 = st.selectbox(
                "Language",
                언어_순서,
                index=언어_순서.index(st.session_state["언어"]),
                format_func=lambda 코드: 언어_이름[코드],
                key="언어_위젯",
                label_visibility="collapsed",
            )
        st.session_state["언어"] = 선택
    else:
        _, 야간_열 = st.columns([8, 2])
    with 야간_열:
        st.session_state["야간"] = st.toggle(
            문구("야간모드"),
            value=st.session_state["야간"],
            key="야간_위젯",
        )


def 테마_적용():
    모드 = "밤" if st.session_state["야간"] else "낮"
    변수 = ";".join(f"{이름}:{값}" for 이름, 값 in 팔레트[모드].items())
    css = 테마_파일.read_text(encoding="utf-8") if 테마_파일.exists() else ""
    st.markdown(f"<style>{글꼴_가져오기}:root{{{변수}}}{css}</style>", unsafe_allow_html=True)


def 공통_시작(언어_선택=True):
    상태_준비()
    도구_표시(언어_선택)
    테마_적용()
    로고_표시()