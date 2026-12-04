import base64
from pathlib import Path

import streamlit as st

from translation import 번역표, 언어_순서, 언어_이름

에셋_폴더 = Path(__file__).resolve().parent / "assets"
로고_파일 = 에셋_폴더 / "kbulogo.png"
스타일_파일 = 에셋_폴더 / "style.css"

팀원_목록 = [
    ("알레", "2555041", "alesct"),
    ("니콜", "2555039", "canlasnicole"),
    ("살사", "2555047", "salsabilaslh"),
]

깃허브_주소 = "https://github.com/alesct/FINAL_PROJECT"
학교_주소 = "경기도 남양주시 진접읍 경복대로 425"

깃허브_아이콘 = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.921.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></svg>'


팔레트 = {
    "낮": {
        "--잉크": "#0E3B43",
        "--바탕": "#EDF2F0",
        "--면": "#FFFFFF",
        "--선": "#C9D6D2",
        "--강조": "#F28E2B",
        "--흐린글씨": "#4F666B",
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
        "--잉크": "#F1F5F9",
        "--바탕": "#12161F",
        "--면": "#1A202C",
        "--선": "#2D3748",
        "--강조": "#F28E2B",
        "--흐린글씨": "#94A3B8",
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
    쿼리 = st.query_params

    if "언어" not in st.session_state:
        요청_언어 = 쿼리.get("lang", "ko")
        st.session_state["언어"] = (
            요청_언어 if 요청_언어 in 언어_순서 else "ko"
        )

    if "야간" not in st.session_state:
        st.session_state["야간"] = 쿼리.get("night", "0") == "1"

    현재_언어 = st.session_state["언어"]
    현재_야간 = "1" if st.session_state["야간"] else "0"

    if 쿼리.get("lang") != 현재_언어:
        st.query_params["lang"] = 현재_언어

    if 쿼리.get("night") != 현재_야간:
        st.query_params["night"] = 현재_야간


def 이동_주소(경로="/"):
    언어 = st.session_state.get("언어", "ko")
    야간 = int(st.session_state.get("야간", False))
    return f"{경로}?lang={언어}&night={야간}"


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


def 테마_적용(홈=False):
    야간 = st.session_state.get("야간", False)
    모드 = "밤" if 야간 else "낮"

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

    st.markdown(
        f"<style>{style}\n:root{{{css}}}</style>",
        unsafe_allow_html=True,
    )


def 로고_표시():
    상태_준비()

    주소 = 이동_주소("/").replace("&", "&amp;")

    st.markdown(
        f'<a class="고정-로고" href="{주소}" '
        f'target="_self" title="Home">{로고_html()}</a>',
        unsafe_allow_html=True,
    )


def 언어_변경():
    st.session_state["언어"] = st.session_state["언어_위젯"]


def 야간_변경():
    st.session_state["야간"] = st.session_state["야간_위젯"]


def 언어_상자():
    st.selectbox(
        "Language",
        언어_순서,
        index=언어_순서.index(st.session_state["언어"]),
        format_func=lambda 코드: 언어_이름[코드],
        key="언어_위젯",
        on_change=언어_변경,
        label_visibility="collapsed",
    )


def 야간_스위치():
    st.toggle(
        문구("야간모드"),
        value=st.session_state["야간"],
        key="야간_위젯",
        on_change=야간_변경,
    )


def 도구_표시(언어_선택=True, 야간_선택=False):
    상태_준비()

    if 언어_선택 and 야간_선택:
        _, 야간_열, 언어_열 = st.columns([6, 2, 2])
    elif 언어_선택:
        _, 언어_열 = st.columns([8, 2])
        야간_열 = None
    elif 야간_선택:
        _, 야간_열 = st.columns([8, 2])
        언어_열 = None
    else:
        return

    if 언어_열 is not None:
        with 언어_열:
            언어_상자()

    if 야간_열 is not None:
        with 야간_열:
            야간_스위치()


def 공통_시작(언어_선택=True, 야간_선택=False):
    상태_준비()
    도구_표시(언어_선택, 야간_선택)
    테마_적용(홈=False)
    로고_표시()


def 팀원_html(이름, 학번, 아이디):
    return (
        f'<a href="https://github.com/{아이디}" target="_blank" rel="noopener noreferrer" '
        f'title="{이름} ({학번})" '
        'style="display:inline-flex;align-items:center;gap:4px;color:inherit;text-decoration:none;opacity:0.8;">'
        f'<span style="display:inline-flex;width:15px;height:15px;">{깃허브_아이콘}</span>'
        f'<span>@{아이디}</span>'
        '</a>'
    )


def 푸터_html():
    팀 = "".join(팀원_html(이름, 학번, 아이디) for 이름, 학번, 아이디 in 팀원_목록)

    return (
        '<div style="'
        'position:fixed;'
        'bottom:0;'
        'left:0;'
        'width:100%;'
        'z-index:999;'
        'padding:10px 16px;'
        'background:var(--page-bg, #E4F3FB);'
        'border-top:1px solid var(--border, rgba(34,36,43,0.12));'
        'display:flex;'
        'flex-direction:column;'
        'align-items:center;'
        'justify-content:center;'
        'text-align:center;'
        'gap:4px;'
        'font-size:12px;'
        'color:var(--text-muted, #30333C);'
        '">'
        '<div style="display:flex;align-items:center;justify-content:center;flex-wrap:wrap;gap:14px;">'
        f'<a href="{깃허브_주소}" target="_blank" rel="noopener noreferrer" title="Project Repository" '
        'style="display:inline-flex;align-items:center;gap:5px;color:inherit;text-decoration:none;font-weight:600;">'
        f'<span style="display:inline-flex;width:15px;height:15px;">{깃허브_아이콘}</span>'
        '<span>FINAL_PROJECT</span>'
        '</a>'
        '<span style="opacity:0.4;">|</span>'
        f'{팀}'
        '</div>'
        '<div style="font-size:11px;opacity:0.75;">경복대학교 · © 2026</div>'
        '</div>'
    )


def 공통_푸터_표시():
    st.markdown(푸터_html(), unsafe_allow_html=True)