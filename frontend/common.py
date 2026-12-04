import base64
from pathlib import Path

import streamlit as st

from translation import 번역표, 언어_순서, 언어_이름
from urllib.parse import quote

에셋_폴더 = Path(__file__).resolve().parent / "assets"
로고_파일 = 에셋_폴더 / "kbulogo.png"
스타일_파일 = 에셋_폴더 / "style.css"
테마_파일 = 에셋_폴더 / "theme.css"
깃허브_주소 = "https://github.com/alesct/FINAL_PROJECT"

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
    if "언어" not in st.session_state:
        요청_언어 = st.query_params.get("lang", "ko")
        st.session_state["언어"] = (
            요청_언어 if 요청_언어 in 언어_순서 else "ko"
        )

    if "night" in st.query_params:
        st.session_state["야간"] = st.query_params.get("night") == "1"
    elif "야간" not in st.session_state:
        st.session_state["야간"] = False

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
        if 홈 and 스타일_파일.exists()
        else ""
    )

    theme = (
        테마_파일.read_text(encoding="utf-8")
        if 테마_파일.exists()
        else ""
    )

    격자색 = "rgba(241, 245, 249, 0.05)" if 야간 else "rgba(14, 59, 67, 0.07)"
    홈_보정 = (
        ".stApp{"
        "background-color:var(--바탕)!important;"
        f"background-image:linear-gradient({격자색} 1px, transparent 1px),linear-gradient(90deg, {격자색} 1px, transparent 1px)!important;"
        "background-size:28px 28px!important;"
        "color:var(--잉크)!important;"
        "}"
        + (
            ".흐름{background:#1A202C!important;color:#F1F5F9!important;border:1.5px solid #2D3748!important;}"
            ".흐름-제목{color:#F1F5F9!important;}"
            ".단계-설명{color:#94A3B8!important;}"
            "[data-testid='stPageLink'] a{background:#F28E2B!important;border-color:#F28E2B!important;}"
            "[data-testid='stPageLink'] a,[data-testid='stPageLink'] a p{color:#12161F!important;}"
            if 야간
            else ""
        )
        if 홈
        else ""
    )

    mvc_css = (
        ".mvc-chip{"
        "position:fixed!important;"
        "bottom:72px!important;"
        "right:24px!important;"
        "z-index:9999!important;"
        "display:flex!important;"
        "flex-direction:column!important;"
        "align-items:flex-end!important;"
        "}"
        ".mvc-toggle{"
        "position:absolute!important;"
        "opacity:0!important;"
        "pointer-events:none!important;"
        "}"
        ".mvc-backdrop{"
        "position:fixed!important;"
        "inset:0!important;"
        "background:transparent!important;"
        "opacity:0!important;"
        "pointer-events:none!important;"
        "z-index:9997!important;"
        "transition:opacity 0.25s ease!important;"
        "}"
        ".mvc-toggle:checked ~ .mvc-backdrop{"
        "opacity:1!important;"
        "pointer-events:auto!important;"
        "}"
        ".mvc-panel{"
        "position:relative!important;"
        "z-index:9999!important;"
        "width:320px!important;"
        "max-width:calc(100vw - 48px)!important;"
        "margin-bottom:12px!important;"
        "padding:18px!important;"
        "border-radius:16px!important;"
        "background:var(--mvc-glass-bg,rgba(255,255,255,0.88))!important;"
        "backdrop-filter:blur(12px)!important;"
        "-webkit-backdrop-filter:blur(12px)!important;"
        "border:1px solid rgba(0,0,0,0.06)!important;"
        "box-shadow:0 12px 32px rgba(0,0,0,0.08),0 2px 6px rgba(0,0,0,0.04)!important;"
        "opacity:0!important;"
        "transform:translateY(10px) scale(0.95)!important;"
        "transform-origin:bottom right!important;"
        "pointer-events:none!important;"
        "visibility:hidden!important;"
        "transition:opacity 0.32s cubic-bezier(0.16,1,0.3,1),transform 0.32s cubic-bezier(0.16,1,0.3,1),visibility 0.32s!important;"
        "}"
        ".mvc-toggle:checked ~ .mvc-panel{"
        "opacity:1!important;"
        "transform:translateY(0) scale(1)!important;"
        "pointer-events:auto!important;"
        "visibility:visible!important;"
        "}"
        ".mvc-intro{"
        "margin:0 0 14px 0!important;"
        "font-size:13px!important;"
        "line-height:1.45!important;"
        "color:var(--text-secondary,#475569)!important;"
        "font-weight:500!important;"
        "}"
        ".mvc-row{"
        "display:flex!important;"
        "align-items:center!important;"
        "gap:12px!important;"
        "padding:10px 12px!important;"
        "border-radius:12px!important;"
        "background:var(--surface,rgba(248,250,252,0.85))!important;"
        "border:1px solid var(--border-color,rgba(0,0,0,0.04))!important;"
        "margin-bottom:8px!important;"
        "}"
        ".mvc-row:last-child{"
        "margin-bottom:0!important;"
        "}"
        ".mvc-badge{"
        "flex-shrink:0!important;"
        "width:30px!important;"
        "height:30px!important;"
        "border-radius:9px!important;"
        "display:inline-flex!important;"
        "align-items:center!important;"
        "justify-content:center!important;"
        "font-size:13px!important;"
        "font-weight:700!important;"
        "}"
        ".mvc-row--pink .mvc-badge{background:#FCE7F3!important;color:#DB2777!important;}"
        ".mvc-row--green .mvc-badge{background:#DCFCE7!important;color:#16A34A!important;}"
        ".mvc-row--blue .mvc-badge{background:#E0F2FE!important;color:#0284C7!important;}"
        ".mvc-row div{display:flex!important;flex-direction:column!important;gap:2px!important;min-width:0!important;}"
        ".mvc-row b{font-size:13.5px!important;font-weight:600!important;color:var(--text-primary,#0F172A)!important;line-height:1.25!important;}"
        ".mvc-row em{font-style:normal!important;font-weight:500!important;color:var(--text-secondary,#64748B)!important;font-size:12px!important;margin-left:4px!important;}"
        ".mvc-row small{font-size:12px!important;color:var(--text-secondary,#64748B)!important;line-height:1.35!important;}"
        ".mvc-chip-button{"
        "position:relative!important;"
        "z-index:9999!important;"
        "display:inline-flex!important;"
        "align-items:center!important;"
        "justify-content:center!important;"
        "height:42px!important;"
        "min-width:78px!important;"
        "padding:0 16px!important;"
        "border-radius:999px!important;"
        "background:var(--card-bg,rgba(255,255,255,0.94))!important;"
        "backdrop-filter:blur(12px)!important;"
        "-webkit-backdrop-filter:blur(12px)!important;"
        "border:1px solid var(--border-color,rgba(0,0,0,0.08))!important;"
        "box-shadow:0 6px 20px rgba(0,0,0,0.08),0 1px 3px rgba(0,0,0,0.04)!important;"
        "color:var(--text-primary,#0F172A)!important;"
        "font-size:13px!important;"
        "font-weight:600!important;"
        "letter-spacing:0.02em!important;"
        "cursor:pointer!important;"
        "user-select:none!important;"
        "transition:transform 0.25s cubic-bezier(0.16,1,0.3,1),box-shadow 0.25s cubic-bezier(0.16,1,0.3,1),background 0.25s ease,min-width 0.25s cubic-bezier(0.16,1,0.3,1),padding 0.25s cubic-bezier(0.16,1,0.3,1)!important;"
        "}"
        ".mvc-chip-button:hover{"
        "transform:translateY(-2px)!important;"
        "box-shadow:0 10px 26px rgba(0,0,0,0.12),0 2px 6px rgba(0,0,0,0.05)!important;"
        "}"
        ".mvc-toggle:checked ~ .mvc-chip-button{"
        "min-width:42px!important;"
        "width:42px!important;"
        "padding:0!important;"
        "background:#0F172A!important;"
        "color:#FFFFFF!important;"
        "border-color:rgba(15,23,42,0.15)!important;"
        "}"
        ".mvc-face{"
        "display:inline-flex!important;"
        "align-items:center!important;"
        "gap:7px!important;"
        "transition:opacity 0.2s ease,transform 0.25s cubic-bezier(0.16,1,0.3,1)!important;"
        "}"
        ".mvc-face--close{"
        "position:absolute!important;"
        "opacity:0!important;"
        "transform:rotate(-90deg) scale(0.75)!important;"
        "font-size:15px!important;"
        "}"
        ".mvc-toggle:checked ~ .mvc-chip-button .mvc-face--open{"
        "opacity:0!important;"
        "transform:rotate(90deg) scale(0.75)!important;"
        "}"
        ".mvc-toggle:checked ~ .mvc-chip-button .mvc-face--close{"
        "opacity:1!important;"
        "transform:rotate(0deg) scale(1)!important;"
        "}"
        ".mvc-dots{display:inline-flex!important;align-items:center!important;gap:3px!important;}"
        ".mvc-dots i{width:5px!important;height:5px!important;border-radius:50%!important;display:block!important;}"
        ".mvc-dots i:nth-child(1){background:#EC4899!important;}"
        ".mvc-dots i:nth-child(2){background:#22C55E!important;}"
        ".mvc-dots i:nth-child(3){background:#0EA5E9!important;}"
        ".stMainBlockContainer,.block-container{"
        "padding-bottom:90px!important;"
        "}"
    )

    st.markdown(
        f"<style>{style}\n{theme}\n:root{{{css}}}\n"
        ".stApp{background:var(--page-bg);color:var(--text);}\n"
        f"{홈_보정}\n{mvc_css}</style>",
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


def 도구_표시(언어_선택=True, 야간_선택=False):

    if 언어_선택 and 야간_선택:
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

        with 야간_열:
            st.toggle(
                문구("야간모드"),
                key="야간_위젯",
            )
            st.session_state["야간"] = st.session_state["야간_위젯"]
            st.query_params["night"] = "1" if st.session_state["야간"] else "0"

    elif 언어_선택:
        _, 언어_열 = st.columns([8, 2])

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

    elif 야간_선택:
        _, 야간_열 = st.columns([8, 2])

        with 야간_열:
            st.toggle(
                문구("야간모드"),
                key="야간_위젯",
            )
            st.session_state["야간"] = st.session_state["야간_위젯"]
            st.query_params["night"] = "1" if st.session_state["야간"] else "0"


def 공통_시작(언어_선택=True, 야간_선택=False, 홈=False):
    상태_준비()
    도구_표시(언어_선택, 야간_선택)
    테마_적용(홈=홈)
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