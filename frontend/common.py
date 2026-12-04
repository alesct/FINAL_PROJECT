import base64
import logging
from pathlib import Path

import streamlit as st

from translation import 기본_언어, 대체_언어, 번역표, 언어_순서, 언어_이름


로그 = logging.getLogger(__name__)
_알린_빠진_키 = set()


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
        요청_언어 = st.query_params.get("lang", 기본_언어)
        st.session_state["언어"] = (
            요청_언어 if 요청_언어 in 언어_순서 else 기본_언어
        )

    # 언어 선택 상자를 바꾸면 Streamlit이 다시 실행되는데, 그때 위젯 값은 이미 바뀌어 있다.
    # 여기서 먼저 반영해야 set_page_config 제목이나 대화창 제목처럼
    # 도구_표시()보다 위에서 쓰는 문구도 새 언어로 나온다.
    if st.session_state.get("언어_위젯") in 언어_순서:
        st.session_state["언어"] = st.session_state["언어_위젯"]

    if "야간" not in st.session_state:
        st.session_state["야간"] = st.query_params.get("night", "0") == "1"

    # The toggle has its own widget key. Initialize it only once.
    if "야간_위젯" not in st.session_state:
        st.session_state["야간_위젯"] = st.session_state["야간"]


def 문구(키, **값):
    """번역표에서 현재 언어의 문장을 찾는다.

    - 선택한 언어 → 영어 → 한국어 순서로, 비어 있지 않은 첫 문장을 쓴다.
    - 번역표에 없는 키는 오류 대신 키 이름을 그대로 보여 준다.
    - 값을 넘기면 문장 속 {이름} 자리를 채운다. 예: 문구("키", 개수=3)
      값을 넘기지 않으면 문장을 그대로 돌려준다
      (팀소개부제의 {AI}처럼 중괄호를 표시용으로 쓰는 문장이 있기 때문).
    """
    문장들 = 번역표.get(키)
    if 문장들 is None:
        if 키 not in _알린_빠진_키:
            _알린_빠진_키.add(키)
            로그.warning("번역표에 없는 키입니다: %s", 키)
        return 키

    언어 = st.session_state.get("언어", 기본_언어)
    문장 = next(
        (
            문장들[언어_순서.index(코드)]
            for 코드 in (언어, *대체_언어)
            if 코드 in 언어_순서 and 문장들[언어_순서.index(코드)]
        ),
        키,
    )

    if not 값:
        return 문장
    try:
        return 문장.format(**값)
    except (KeyError, IndexError, ValueError):
        로그.warning("번역 문장의 자리 표시자를 채우지 못했습니다: %s", 키)
        return 문장


def 페이지_설정(제목_키, **설정):
    """모듈 페이지 맨 위에서 st.set_page_config 대신 부른다.

    언어 상태를 먼저 준비한 다음, 번역된 탭 제목으로 set_page_config를 호출한다.
    상태_준비()는 session_state와 주소의 값을 읽기만 하고 화면 요소를 만들지 않으므로,
    set_page_config가 "첫 Streamlit 명령"이어야 하는 이전 버전에서도 안전하다.
    """
    상태_준비()
    st.set_page_config(page_title=문구(제목_키), **설정)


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


def _언어_상자():
    """언어 선택 상자. 도구_표시()와 언어_선택_표시()가 같은 위젯(키 "언어_위젯")을 쓴다."""
    선택 = st.selectbox(
        "Language",
        언어_순서,
        index=언어_순서.index(st.session_state["언어"]),
        format_func=lambda 코드: 언어_이름[코드],
        key="언어_위젯",
        label_visibility="collapsed",
    )

    st.session_state["언어"] = 선택


def 언어_선택_표시():
    """야간 모드 토글과 테마 없이 언어 선택 상자만 표시한다.

    공통_시작()을 쓰지 않는 페이지(RAG)용이다. 화면 구성과 스타일은 그대로 두고,
    도구_표시()와 같은 위젯과 같은 주소(?lang=, ?night=) 동기화를 쓴다.
    """
    상태_준비()
    _, 언어_열 = st.columns([8, 2])
    with 언어_열:
        _언어_상자()
    주소_맞추기()


def 도구_표시(언어_선택=True):
    if 언어_선택:
        _, 야간_열, 언어_열 = st.columns([6, 2, 2])

        with 언어_열:
            _언어_상자()
    else:
        _, 야간_열 = st.columns([8, 2])

    with 야간_열:
        st.toggle(
            문구("야간모드"),
            key="야간_위젯",
        )

    st.session_state["야간"] = st.session_state["야간_위젯"]
    주소_맞추기()


def 주소_맞추기():
    """주소창의 ?lang=, ?night= 값을 현재 상태와 맞춘다.

    페이지 이동(카드, 로고)은 전체 새로고침이라 세션이 새로 시작되고,
    상태_준비()가 이 값을 다시 읽는다. 여기서 맞춰 두면 새로고침해도 선택이 유지된다.
    같은 값이면 쓰지 않으며, faq·team 같은 다른 주소 값은 건드리지 않는다.
    """
    목표 = {
        "lang": st.session_state["언어"],
        "night": str(int(st.session_state["야간"])),
    }
    for 이름, 값 in 목표.items():
        if st.query_params.get(이름) != 값:
            st.query_params[이름] = 값


def 공통_시작(언어_선택=True):
    상태_준비()
    도구_표시(언어_선택)
    테마_적용()
    로고_표시()
