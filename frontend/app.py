import os
from pathlib import Path
from urllib.parse import quote

import requests
import streamlit as st

from common import 공통_시작, 문구

현재_폴더 = Path(__file__).resolve().parent
에셋_폴더 = 현재_폴더 / "assets"
스타일_파일 = 에셋_폴더 / "style.css"

백엔드_주소 = os.getenv("BACKEND_URL", "http://localhost:8000")
깃허브_주소 = "https://github.com/alesct/FINAL_PROJECT"
교수_깃허브_주소 = "https://github.com/ancestor9"
학교_주소 = "경기도 남양주시 진접읍 경복대로 425"
지도_주소 = "https://www.google.com/maps/search/?api=1&query=" + quote(학교_주소)

팀원_목록 = [
    ("알레", "2555041", "alesct"),
    ("니콜", "2555039", "canlasnicole"),
    ("살사", "2555047", "salsabilaslh"),
]

아이콘 = {
    "대화": '<svg viewBox="0 0 24 24"><path d="M4 5h16v11H9l-5 4z"/><path d="M8 9h8M8 12h5"/></svg>',
    "막대": '<svg viewBox="0 0 24 24"><path d="M4 4v16h16"/><rect x="7" y="12" width="3" height="6"/><rect x="12" y="8" width="3" height="10"/><rect x="17" y="5" width="3" height="13"/></svg>',
    "사진": '<svg viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="9" cy="10" r="1.6"/><path d="M3 17l5-4 4 3 3-2 6 4"/></svg>',
    "상자": '<svg viewBox="0 0 24 24"><path d="M4 8V4h4M16 4h4v4M20 16v4h-4M8 20H4v-4"/><rect x="9" y="9" width="6" height="6"/></svg>',
    "문서": '<svg viewBox="0 0 24 24"><path d="M6 3h8l4 4v5"/><path d="M6 3v18h6"/><circle cx="16" cy="17" r="3"/><path d="M18.2 19.2L21 22"/></svg>',
}

모듈_목록 = [
    {"번호": 1, "경로": "pages/1_Gemini.py", "아이콘": "대화"},
    {"번호": 2, "경로": "pages/2_Data_ML.py", "아이콘": "막대"},
    {"번호": 3, "경로": "pages/3_CNN.py", "아이콘": "사진"},
    {"번호": 4, "경로": "pages/4_YOLO.py", "아이콘": "상자"},
    {"번호": 5, "경로": "pages/5_RAG.py", "아이콘": "문서"},
]

st.set_page_config(
    page_title="분석 노트",
    layout="wide",
    initial_sidebar_state="collapsed",
)


def 스타일_적용():
    if 스타일_파일.exists():
        css = 스타일_파일.read_text(encoding="utf-8")
        st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


def 머리말_html():
    return (
        '<div class="머리말">'
        f'<div class="머리말-제목">{문구("제목")}</div>'
        '</div>'
    )


def 카드_html(모듈):
    번호 = 모듈["번호"]
    return (
        '<div class="카드">'
        f'<div class="카드-번호">{문구("모듈")} {번호}</div>'
        f'<div class="카드-아이콘">{아이콘[모듈["아이콘"]]}</div>'
        f'<div class="카드-제목">{문구(f"모듈{번호}제목")}</div>'
        f'<div class="카드-설명">{문구(f"모듈{번호}설명")}</div>'
        '</div>'
    )


def 링크_표시(경로):
    try:
        st.page_link(경로, label=문구("바로가기"))
    except Exception:
        st.markdown(f'<div class="준비중">{문구("준비중")}</div>', unsafe_allow_html=True)


def 흐름_html():
    단계_목록 = [
        (문구("단계1"), "Streamlit · View"),
        (문구("단계2"), "FastAPI · Controller"),
        (문구("단계3"), "Service · Model"),
        (문구("단계4"), 문구("단계4설명")),
    ]
    단계들 = "".join(
        f'<div class="단계"><div class="단계-이름">{이름}</div><div class="단계-설명">{설명}</div></div>'
        for 이름, 설명 in 단계_목록
    )
    return (
        '<div class="흐름">'
        f'<div class="흐름-제목">{문구("흐름제목")}<span class="표시">MVC</span></div>'
        f'<div class="흐름-단계들">{단계들}</div>'
        '</div>'
    )


def 바로가기_html():
    상태_주소 = f"/?lang={st.session_state['언어']}&amp;night={int(st.session_state['야간'])}&amp;faq=1"
    return (
        '<div class="바로가기-줄">'
        f'<a href="{교수_깃허브_주소}" target="_blank" rel="noopener"><span>{문구("교수저장소")}</span><span>→</span></a>'
        f'<a href="{상태_주소}" target="_self"><span>{문구("자주묻는질문")}</span><span>→</span></a>'
        '</div>'
    )


def 자주묻는질문_표시():
    for 번호 in range(1, 5):
        with st.expander(문구(f"질문{번호}")):
            st.write(문구(f"답{번호}"))


def 개인_질문_표시():
    st.subheader(문구("개인질문제목"))
    st.caption(문구("개인질문설명"))
    with st.form("개인_질문_폼", clear_on_submit=True):
        이름 = st.text_input(문구("이름라벨"), max_chars=50, key="질문_이름")
        이메일 = st.text_input(문구("이메일라벨"), max_chars=100, key="질문_이메일")
        질문 = st.text_area(문구("질문라벨"), max_chars=1000, key="질문_내용")
        제출 = st.form_submit_button(문구("보내기"))
    if not 제출:
        return
    if not (이름.strip() and 이메일.strip() and 질문.strip()) or "@" not in 이메일:
        st.warning(문구("입력필요"))
        return
    try:
        응답 = requests.post(
            f"{백엔드_주소}/faq/question",
            json={
                "이름": 이름.strip(),
                "이메일": 이메일.strip(),
                "질문": 질문.strip(),
                "언어": st.session_state["언어"],
            },
            timeout=20,
        )
        응답.raise_for_status()
    except requests.RequestException:
        st.error(문구("전송실패"))
        return
    st.success(문구("전송성공"))


def 질문_창_열기():
    @st.dialog(문구("자주묻는질문"), width="large")
    def 창():
        자주묻는질문_표시()
        개인_질문_표시()

    창()


def 팀원_html(이름, 학번, 아이디):
    return (
        f'<a class="팀원" href="https://github.com/{아이디}" target="_blank" rel="noopener noreferrer" title="{이름}">'
        f'<img src="https://github.com/{아이디}.png?size=112" alt="{이름}">'
        f'<span>{학번}</span>'
        '</a>'
    )


def 푸터_html():
    팀 = "".join(팀원_html(이름, 학번, 아이디) for 이름, 학번, 아이디 in 팀원_목록)
    return (
        '<div class="바닥글">'
        '<div class="바닥글-본문">'
        '<div class="바닥글-학교">'
        f'<a class="바닥글-주소" href="{지도_주소}" target="_blank" rel="noopener noreferrer">{학교_주소}</a>'
        f'<div class="바닥글-팀">{팀}</div>'
        '</div>'
        '<div class="바닥글-맨아래">'
        f'<span>© 2026 {문구("학교명")}</span>'
        f'<a href="{깃허브_주소}" target="_blank" rel="noopener noreferrer">GitHub</a>'
        '</div>'
        '</div>'
    )


스타일_적용()
공통_시작()

st.markdown(머리말_html(), unsafe_allow_html=True)

열들 = st.columns(len(모듈_목록), gap="small")
for 열, 모듈 in zip(열들, 모듈_목록):
    with 열:
        st.markdown(카드_html(모듈), unsafe_allow_html=True)
        링크_표시(모듈["경로"])

st.markdown(흐름_html(), unsafe_allow_html=True)
st.markdown(바로가기_html(), unsafe_allow_html=True)
st.markdown(푸터_html(), unsafe_allow_html=True)

if st.query_params.get("faq") == "1":
    del st.query_params["faq"]
    질문_창_열기()