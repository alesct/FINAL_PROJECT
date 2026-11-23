import base64
from pathlib import Path

import streamlit as st

from translation import 번역표, 언어_순서, 언어_이름


에셋_폴더 = Path(__file__).resolve().parent / "assets"
로고_파일 = 에셋_폴더 / "kbulogo.png"
스타일_파일 = 에셋_폴더 / "style.css"
테마_파일 = 에셋_폴더 / "theme.css"


팔레트 = {
    "낮": {
        "--page-bg": "#E4F3FB",
        "--surface": "#F3FAFE",
        "--surface-alt": "#D3EBF8",
        "--text": "#22242B",
        "--text-muted": "#30333C",
        "--border": "rgba(34,36,43,0.12)",
        "--shadow": "rgba(34,36,43,0.07)",
        "--overlay": "rgba(34,36,43,0.38)",
        "--card-bg": "rgba(243,250,254,0.94)",
        "--mvc-glass-bg": "rgba(243,250,254,0.88)",
        "--text-primary": "#22242B",
        "--text-secondary": "#30333C",
        "--border-color": "rgba(34,36,43,0.12)",
    },
    "밤": {
        "--page-bg": "#12161F",
        "--surface": "#1A202C",
        "--surface-alt": "#242C3D",
        "--text": "#F1F5F9",
        "--text-muted": "#94A3B8",
        "--border": "rgba(241,245,249,0.12)",
        "--shadow": "rgba(0,0,0,0.35)",
        "--overlay": "rgba(0,0,0,0.60)",
        "--card-bg": "rgba(26,32,44,0.92)",
        "--mvc-glass-bg": "rgba(26,32,44,0.85)",
        "--text-primary": "#F1F5F9",
        "--text-secondary": "#94A3B8",
        "--border-color": "rgba(241,245,249,0.12)",
    },
}


def 상태_준비():
    if "언어" not in st.session_state:
        요청_언어 = st.query_params.get("lang", "ko")
        st.session_state["언어"] = (
            요청_언어 if 요청_언어 in 언어_순서 else "ko"
        )

    if "야간" not in st.session_state:
        st.session_state["야간"] = st.query_params.get("night", "0") == "1"

    # The toggle has its own widget key. Initialize it only once.
    if "야간_위젯" not in st.session_state:
        st.session_state["야간_위젯"] = st.session_state["야간"]


def 문구(키):
    언어 = st.session_state.get("언어", "ko")
    위치 = 언어_순서.index(언어)
    return 번역표[키][위치]


def 로고_html():
    if 로고_파일.exists():
        확장자 = 로고_파일.suffix.lower().lstrip(".")
        형식 = "jpeg" if 확장자 in ("jpg", "jpeg") else 확장자
        데이터 = base64.b64encode(로고_파일.read_bytes()).decode("ascii")
        return (
            f'<img src="data:image/{형식};base64,{데이터}" '
            'alt="경복대학교">'
        )

    return '<span class="로고-글자">경복대학교</span>'


def 테마_적용():
    모드 = "밤" if st.session_state.get("야간", False) else "낮"

    변수 = {
        "--pink": "#F28DB5",
        "--blue": "#79C9ED",
        "--green": "#91D99B",
        "--yellow": "#FFE477",
        "--charcoal": "#22242B",
        "--charcoal-secondary": "#30333C",
        "--light-bg": "#F5F6F8",
        "--white": "#FFFFFF",
        "--secondary-text": "#AEB4BC",
        "--page-accent": "#91D99B",
        "--accent-soft": "rgba(145,217,155,0.14)",
        "--font-sans": "'Outfit', 'IBM Plex Sans KR', sans-serif",
        **팔레트[모드],
    }

    css = ";".join(f"{이름}:{값}" for 이름, 값 in 변수.items())

    style = (
        스타일_파일.read_text(encoding="utf-8")
        if 스타일_파일.exists()
        else ""
    )
    theme = (
        테마_파일.read_text(encoding="utf-8")
        if 테마_파일.exists()
        else ""
    )

    st.markdown(
        f"<style>{style}\\n:root{{{css}}}\\n{theme}</style>",
        unsafe_allow_html=True,
    )


def 로고_표시():
    상태_준비()
    주소 = (
        f"/?lang={st.session_state['언어']}"
        f"&amp;night={int(st.session_state['야간'])}"
    )

    st.markdown(
        f'<a class="고정-로고" href="{주소}" '
        f'target="_self" title="Home">{로고_html()}</a>',
        unsafe_allow_html=True,
    )


def 도구_표시(언어_선택=True):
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
        st.toggle(
            문구("야간모드"),
            key="야간_위젯",
        )

   
    st.session_state["야간"] = st.session_state["야간_위젯"]


def 공통_시작(언어_선택=True):
    상태_준비()
    도구_표시(언어_선택)
    테마_적용()
    로고_표시()
