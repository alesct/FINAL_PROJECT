import base64
import os
from pathlib import Path

import streamlit as st

현재_폴더 = Path(__file__).resolve().parent
에셋_폴더 = 현재_폴더 / "assets"
스타일_파일 = 에셋_폴더 / "style.css"
로고_파일 = 에셋_폴더 / "logo.png"

백엔드_주소 = os.getenv("BACKEND_URL", "http://localhost:8000")
깃허브_주소 = "https://github.com/alesct/FINAL_PROJECT"

팀원_목록 = [
    ("알레", "2555041"),
    ("니콜", "2555039"),
    ("살사", "2555047"),
]

아이콘 = {
    "대화": '<svg viewBox="0 0 24 24"><path d="M4 5h16v11H9l-5 4z"/><path d="M8 9h8M8 12h5"/></svg>',
    "막대": '<svg viewBox="0 0 24 24"><path d="M4 4v16h16"/><rect x="7" y="12" width="3" height="6"/><rect x="12" y="8" width="3" height="10"/><rect x="17" y="5" width="3" height="13"/></svg>',
    "사진": '<svg viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="9" cy="10" r="1.6"/><path d="M3 17l5-4 4 3 3-2 6 4"/></svg>',
    "상자": '<svg viewBox="0 0 24 24"><path d="M4 8V4h4M16 4h4v4M20 16v4h-4M8 20H4v-4"/><rect x="9" y="9" width="6" height="6"/></svg>',
    "문서": '<svg viewBox="0 0 24 24"><path d="M6 3h8l4 4v5"/><path d="M6 3v18h6"/><circle cx="16" cy="17" r="3"/><path d="M18.2 19.2L21 22"/></svg>',
}

모듈_목록 = [
    {"번호": 1, "제목": "Gemini 웹훅", "설명": "질문을 보내면 Gemini가 답을 돌려줍니다.", "경로": "pages/1_Gemini.py", "아이콘": "대화"},
    {"번호": 2, "제목": "데이터 분석", "설명": "표 데이터에서 패턴을 찾고 결과를 예측합니다.", "경로": "pages/2_Data_ML.py", "아이콘": "막대"},
    {"번호": 3, "제목": "CNN 분류", "설명": "사진 한 장을 보고 강아지인지 고양이인지 가려냅니다.", "경로": "pages/3_CNN.py", "아이콘": "사진"},
    {"번호": 4, "제목": "YOLO 탐지", "설명": "사진 속 물체를 모두 찾아 상자로 표시합니다.", "경로": "pages/4_YOLO.py", "아이콘": "상자"},
    {"번호": 5, "제목": "RAG 검색", "설명": "문서에서 근거를 찾아 답과 함께 보여줍니다.", "경로": "pages/5_RAG.py", "아이콘": "문서"},
]

흐름_단계 = [
    ("사진 올리기", "Streamlit 화면 (View)"),
    ("요청 보내기", "FastAPI 라우터 (Controller)"),
    ("모델 돌리기", "서비스 계층 (Model)"),
    ("결과 확인하기", "라벨, 상자, 점수"),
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


def 로고_html():
    if 로고_파일.exists():
        데이터 = base64.b64encode(로고_파일.read_bytes()).decode("ascii")
        return f'<img src="data:image/png;base64,{데이터}" alt="경복대학교">'
    return '<span class="로고-글자">경복대학교</span>'


def 머리말_html():
    return (
        '<div class="머리말">'
        '<div class="머리말-제목">사진 한 장, 표 하나에서<br>답을 읽어내는 분석 노트</div>'
        '<p class="머리말-설명">다섯 개의 모듈이 한 화면에 모여 있습니다. '
        '모듈을 고르고 사진이나 질문을 넣으면 결과가 바로 나옵니다.</p>'
        '</div>'
    )


def 카드_html(모듈):
    return (
        '<div class="카드">'
        f'<div class="카드-번호">모듈 {모듈["번호"]}</div>'
        f'<div class="카드-아이콘">{아이콘[모듈["아이콘"]]}</div>'
        f'<div class="카드-제목">{모듈["제목"]}</div>'
        f'<div class="카드-설명">{모듈["설명"]}</div>'
        '</div>'
    )


def 링크_표시(경로):
    try:
        st.page_link(경로, label="바로가기")
    except Exception:
        st.markdown('<div class="준비중">준비 중</div>', unsafe_allow_html=True)


def 흐름_html():
    단계들 = "".join(
        f'<div class="단계"><div class="단계-이름">{이름}</div><div class="단계-설명">{설명}</div></div>'
        for 이름, 설명 in 흐름_단계
    )
    return (
        '<div class="흐름">'
        '<div class="흐름-제목">요청 하나가 지나가는 길<span class="표시">MVC</span></div>'
        f'<div class="흐름-단계들">{단계들}</div>'
        '</div>'
    )


def 바로가기_html():
    return (
        '<div class="바로가기-줄">'
        f'<a href="{백엔드_주소}/docs" target="_blank" rel="noopener"><span>백엔드 API 문서 열기</span><span>→</span></a>'
        f'<a href="{깃허브_주소}" target="_blank" rel="noopener"><span>GitHub 저장소 보기</span><span>→</span></a>'
        '</div>'
    )


def 푸터_html():
    팀 = "".join(f"<span><b>{이름}</b>학번 {학번}</span>" for 이름, 학번 in 팀원_목록)
    return (
        '<div class="푸터">'
        f'<div class="푸터-로고">{로고_html()}</div>'
        f'<div class="푸터-팀">{팀}</div>'
        f'<a class="푸터-깃" href="{깃허브_주소}" target="_blank" rel="noopener">GitHub</a>'
        '</div>'
    )


스타일_적용()

st.markdown(머리말_html(), unsafe_allow_html=True)

열들 = st.columns(len(모듈_목록), gap="small")
for 열, 모듈 in zip(열들, 모듈_목록):
    with 열:
        st.markdown(카드_html(모듈), unsafe_allow_html=True)
        링크_표시(모듈["경로"])

st.markdown(흐름_html(), unsafe_allow_html=True)
st.markdown(바로가기_html(), unsafe_allow_html=True)
st.markdown(푸터_html(), unsafe_allow_html=True)