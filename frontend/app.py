import os
from html import escape
from urllib.parse import quote

import requests
import streamlit as st

from common import 공통_시작, 문구

백엔드_주소 = os.getenv("BACKEND_URL", "http://localhost:8000")
깃허브_주소 = "https://github.com/alesct/FINAL_PROJECT"
교수_깃허브_주소 = "https://github.com/ancestor9"
교수_유튜브_주소 = "https://www.youtube.com/@ancestor9?app=desktop"
학교_주소 = "경기도 남양주시 진접읍 경복대로 425"

팀원_목록 = [
    ("알레", "2555041", "alesct"),
    ("니콜", "2555039", "canlasnicole"),
    ("살사", "2555047", "salsabilaslh"),
]

깃허브_아이콘 = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.921.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></svg>'

아이콘 = {
    "대화": '<svg viewBox="0 0 24 24"><path d="M4 5h16v11H9l-5 4z"/><path d="M8 9h8M8 12h5"/></svg>',
    "막대": '<svg viewBox="0 0 24 24"><path d="M4 4v16h16"/><rect x="7" y="12" width="3" height="6"/><rect x="12" y="8" width="3" height="10"/><rect x="17" y="5" width="3" height="13"/></svg>',
    "사진": '<svg viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="16" rx="2"/><circle cx="9" cy="10" r="1.6"/><path d="M3 17l5-4 4 3 3-2 6 4"/></svg>',
    "상자": '<svg viewBox="0 0 24 24"><path d="M4 8V4h4M16 4h4v4M20 16v4h-4M8 20H4v-4"/><rect x="9" y="9" width="6" height="6"/></svg>',
    "문서": '<svg viewBox="0 0 24 24"><path d="M6 3h8l4 4v5"/><path d="M6 3v18h6"/><circle cx="16" cy="17" r="3"/><path d="M18.2 19.2L21 22"/></svg>',
}

모듈_목록 = [
    {"번호": 1, "이름": "Gemini", "경로": "pages/1_Gemini.py", "아이콘": "대화", "강조": "pink"},
    {"번호": 2, "이름": "Data & ML", "경로": "pages/2_Data_ML.py", "아이콘": "막대", "강조": "blue"},
    {"번호": 3, "이름": "CNN", "경로": "pages/3_CNN.py", "아이콘": "사진", "강조": "yellow"},
    {"번호": 4, "이름": "YOLO", "경로": "pages/4_YOLO.py", "아이콘": "상자", "강조": "pink"},
    {"번호": 5, "이름": "RAG", "경로": "pages/5_RAG.py", "아이콘": "문서", "강조": "blue"},
]

성찰_강조 = ["DATA → INSIGHT", "MODEL → SERVICE", "TEAM → NEXT"]

기술_목록 = [
    ("python", "Python", "Pillow · Requests · dotenv", "3776AB", "https://www.python.org/"),
    ("fastapi", "FastAPI", "Uvicorn · multipart", "009688", "https://fastapi.tiangolo.com/"),
    ("streamlit", "Streamlit", "Interactive frontend", "FF4B4B", "https://streamlit.io/"),
    ("google", "Google GenAI", "Gemini API", "4285F4", "https://ai.google.dev/"),
    ("pandas", "Pandas", "Data analysis", "150458", "https://pandas.pydata.org/"),
    ("numpy", "NumPy", "Numerical computing", "013243", "https://numpy.org/"),
    ("plotly", "Plotly", "Interactive charts", "3F4F75", "https://plotly.com/"),
    ("scikitlearn", "Scikit-learn", "Machine learning", "F7931E", "https://scikit-learn.org/"),
    ("pytorch", "PyTorch", "TorchVision · CNN", "EE4C2C", "https://pytorch.org/"),
    ("ultralytics", "Ultralytics", "YOLO object detection", "111F68", "https://www.ultralytics.com/"),
]

st.set_page_config(
    page_title="AI 분석 노트",
    layout="wide",
    initial_sidebar_state="collapsed",
)


def 기본_주소():
    return f"/?lang={st.session_state['언어']}&amp;night={int(st.session_state['야간'])}"


def 페이지_주소(모듈):
    파일명 = 모듈["경로"].replace("pages/", "").replace(".py", "")
    페이지명 = 파일명.split("_", 1)[1]
    return f"/{페이지명}?lang={st.session_state['언어']}&amp;night={int(st.session_state['야간'])}"


def 머리말_html():
    부제 = 문구("팀소개부제").replace("{", "<span>").replace("}", "</span>")
    라벨1 = escape(문구("모달제목1"))
    라벨2 = escape(문구("모달제목2"))
    라벨3 = escape(문구("모달제목3"))
    return (
        '<div class="hero-carousel">'
        '<div class="hero-track">'
        '<section class="머리말 hero-slide hero-slide--main">'
        '<div class="hero-decoration" aria-hidden="true">'
        '<span class="hero-sparkle hero-sparkle--pink">✦</span>'
        '<span class="hero-sparkle hero-sparkle--blue">✦</span>'
        '<span class="hero-sparkle hero-sparkle--yellow">✦</span>'
        '<span class="hero-beam hero-beam--pink"></span>'
        '<span class="hero-beam hero-beam--yellow"></span>'
        '<span class="hero-beam hero-beam--blue"></span>'
        '</div>'
        '<div class="머리말-본문">'
        f'<h1 class="머리말-제목"><span>AI</span> {문구("제목")}</h1>'
        f'<p class="머리말-설명">{문구("학교명")} · Data × AI × Insights</p>'
        '</div>'
        '</section>'
        '<section class="머리말 hero-slide hero-slide--team">'
        '<div class="팀-파도" aria-hidden="true"></div>'
        '<div class="팀-소개-문구">'
        f'<div class="팀-소개-제목">{문구("팀소개제목")}</div>'
        f'<div class="팀-소개-제목2">{부제}</div>'
        f'<div class="팀-소개-설명">{문구("팀소개설명")}</div>'
        '</div>'
        '<div class="team-pills">'
        f'<a href="{기본_주소()}&amp;team=insight" target="_self" class="team-pill team-pill--pink" aria-label="{라벨1}">'
        '<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M24 7v5M12 14l-3-3M36 14l3-3"/><rect x="10" y="16" width="28" height="23" rx="10"/><circle cx="19" cy="26" r="2"/><circle cx="29" cy="26" r="2"/><path d="M19 32h10M15 39l-3 4M33 39l3 4"/></svg></a>'
        f'<a href="{기본_주소()}&amp;team=systems" target="_self" class="team-pill team-pill--green" aria-label="{라벨2}">'
        '<svg viewBox="0 0 48 48" aria-hidden="true"><rect x="15" y="15" width="18" height="18" rx="5"/><path d="M21 21h6v6h-6zM24 8v7M24 33v7M8 24h7M33 24h7M13 13l5 5M30 30l5 5M35 13l-5 5M18 30l-5 5"/></svg></a>'
        f'<a href="{기본_주소()}&amp;team=vision" target="_self" class="team-pill team-pill--blue" aria-label="{라벨3}">'
        '<svg viewBox="0 0 48 48" aria-hidden="true"><path d="M7 24s6-11 17-11 17 11 17 11-6 11-17 11S7 24 7 24Z"/><circle cx="24" cy="24" r="6"/><path d="m22 24 2 2 4-5"/></svg></a>'
        '</div>'
        '</section>'
        '</div>'
        '<div class="hero-dots" aria-hidden="true">'
        '<span class="hero-dot hero-dot--one"></span>'
        '<span class="hero-dot hero-dot--two"></span>'
        '</div>'
        '</div>'
    )


def 카드_html(모듈):
    번호 = 모듈["번호"]
    return (
        f'<a class="카드 카드-링크 카드--{모듈["강조"]}" href="{페이지_주소(모듈)}" target="_self">'
        f'<div class="카드-번호">{문구("모듈")} {번호}</div>'
        f'<div class="카드-아이콘">{아이콘[모듈["아이콘"]]}</div>'
        f'<div class="카드-제목">{모듈["이름"]}</div>'
        f'<div class="카드-설명">{문구(f"모듈{번호}설명")}</div>'
        '<span class="카드-화살표" aria-hidden="true">→</span>'
        '</a>'
    )


def faq_카드_html():
    return (
        f'<a class="카드 카드-링크 카드--green faq-card" href="{기본_주소()}&amp;faq=1" target="_self">'
        f'<div class="카드-번호">{문구("자주묻는질문")}</div>'
        '<div class="카드-아이콘">'
        '<svg viewBox="0 0 24 24"><path d="M4 5h16v12H9l-5 4z"/><path d="M9.5 9a2.5 2.5 0 1 1 4.5 1.5c-1.1 1.1-2 1.4-2 3"/><circle cx="12" cy="16.5" r=".7"/></svg>'
        '</div>'
        f'<div class="카드-제목">{문구("자주묻는질문")}</div>'
        '<div class="카드-설명">FAQ</div>'
        '<span class="카드-화살표" aria-hidden="true">→</span>'
        '</a>'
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


def 통계_html():
    return (
        '<div class="alive-stats">'
        f'<div class="alive-stat"><span class="alive-counter" style="--target:5" aria-label="5"></span><small>{문구("통계모듈")}</small></div>'
        f'<div class="alive-stat"><span class="alive-counter" style="--target:3" aria-label="3"></span><small>{문구("통계시선")}</small></div>'
        f'<div class="alive-stat"><span class="alive-counter" style="--target:1" aria-label="1"></span><small>{문구("통계노트")}</small></div>'
        '</div>'
    )


def 성찰_카드_html(번호):
    return (
        '<section class="reflection-card"><span class="reflection-spark">✦</span>'
        f'<small>{성찰_강조[번호 - 1]}</small>'
        f'<h3>{문구(f"성찰{번호}제목")}</h3>'
        f'<p>{문구(f"성찰{번호}내용")}</p></section>'
    )


def 기술_html():
    칸 = "".join(
        f'<a class="tech-link" href="{주소}" target="_blank" rel="noopener noreferrer"><img src="https://cdn.simpleicons.org/{아이디}/{색}" alt=""><b>{이름}</b><small>{설명}</small></a>'
        for 아이디, 이름, 설명, 색, 주소 in 기술_목록
    )
    교수_깃허브 = (
        f'<a class="tech-link" href="{교수_깃허브_주소}" target="_blank" rel="noopener noreferrer">'
        '<img src="https://cdn.simpleicons.org/github/181717" alt="">'
        f'<b>{문구("교수저장소")}</b><small>ancestor9</small></a>'
    )
    교수_유튜브 = (
        f'<a class="tech-link" href="{교수_유튜브_주소}" target="_blank" rel="noopener noreferrer">'
        '<img src="https://cdn.simpleicons.org/youtube/FF0000" alt="">'
        f'<b>{문구("교수유튜브")}</b><small>@ancestor9</small></a>'
    )
    return f'<div class="tech-grid">{칸}{교수_깃허브}{교수_유튜브}</div>'


워크플로_svg = """
<svg class="vision-diagram" viewBox="0 0 920 420" role="img" aria-label="Visual AI workflow">
  <defs>
    <linearGradient id="flowLine" gradientUnits="userSpaceOnUse" x1="120" y1="0" x2="800" y2="0"><stop offset="0" stop-color="#F28DB5"/><stop offset=".52" stop-color="#91D99B"/><stop offset="1" stop-color="#79C9ED"/></linearGradient>
    <filter id="nodeGlow" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="7" result="blur"/><feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
    <marker id="flowArrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0 10 5 0 10z" fill="#AEB4BC"/></marker>
  </defs>
  <path class="workflow-path" d="M124 210H310" marker-end="url(#flowArrow)"/>
  <path class="workflow-path" d="M340 210H550" marker-end="url(#flowArrow)"/>
  <path class="workflow-path" d="M580 210H794" marker-end="url(#flowArrow)"/>
  <path class="workflow-branch" d="M325 210V105M325 210V315M565 210V105M565 210V315"/>
  <g class="workflow-node workflow-node--pink" transform="translate(80 210)" filter="url(#nodeGlow)">
    <circle r="40"/><path d="M-19-12h38v25H-4l-13 9z"/><path d="M-11-3h22M-11 4h15"/>
  </g>
  <g class="workflow-node workflow-node--green" transform="translate(325 105)">
    <rect x="-32" y="-32" width="64" height="64" rx="20"/><path d="M-17 12V-8l17-10 17 10v20M-9 12V1h18v11M0-18v9"/>
  </g>
  <g class="workflow-node workflow-node--green" transform="translate(325 315)">
    <rect x="-32" y="-32" width="64" height="64" rx="20"/><path d="M-18 17 0-17 18 17zM0-8v13M0 12v1"/>
  </g>
  <g class="workflow-node workflow-node--blue" transform="translate(565 105)">
    <rect x="-32" y="-32" width="64" height="64" rx="20"/><rect x="-17" y="-15" width="34" height="29" rx="7"/><circle cx="-7" cy="-2" r="2"/><circle cx="7" cy="-2" r="2"/><path d="M-7 7h14"/>
  </g>
  <g class="workflow-node workflow-node--blue" transform="translate(565 315)">
    <rect x="-32" y="-32" width="64" height="64" rx="20"/><path d="M-16-17h20l12 12v22h-32zM4-17v13h12M-9 4h18M-9 11h13"/>
  </g>
  <g class="workflow-node workflow-node--yellow" transform="translate(840 210)" filter="url(#nodeGlow)">
    <circle r="40"/><path d="M-20 1 0-17 20 1 0 19z"/><path d="M-10 1 0-8 10 1 0 10z"/>
  </g>
  <circle class="workflow-junction" cx="325" cy="210" r="6"/>
  <circle class="workflow-junction" cx="565" cy="210" r="6"/>
</svg>
"""


def 워크플로_설명_html():
    색깔 = ["pink", "green", "blue", "yellow"]
    칸 = "".join(
        f'<div class="flow-step flow-step--{색깔[번호 - 1]}">'
        f'<span class="flow-num">{번호}</span>'
        f'<div><b>{문구(f"흐름{번호}제목")}</b><p>{문구(f"흐름{번호}설명")}</p></div>'
        '</div>'
        for 번호 in range(1, 5)
    )
    return f'<div class="flow-legend">{칸}</div>'


def 팀_모달_열기(종류):
    제목 = {
        "insight": 문구("모달제목1"),
        "systems": 문구("모달제목2"),
        "vision": "✦",
    }[종류]

    @st.dialog(제목, width="large")
    def 창():
        if 종류 == "insight":
            st.markdown(통계_html(), unsafe_allow_html=True)
            탭_목록 = st.tabs([문구("탭발견"), 문구("탭도전"), 문구("탭다음")])
            for 번호, 탭 in enumerate(탭_목록, start=1):
                with 탭:
                    st.markdown(성찰_카드_html(번호), unsafe_allow_html=True)
        elif 종류 == "systems":
            st.markdown(기술_html(), unsafe_allow_html=True)
        else:
            st.markdown(워크플로_svg + 워크플로_설명_html(), unsafe_allow_html=True)

    창()


def 팀원_html(이름, 학번, 아이디):
    return (
        f'<a class="팀원" href="https://github.com/{아이디}" target="_blank" rel="noopener noreferrer" title="{이름}">'
        f'<img src="https://github.com/{아이디}.png?size=160" alt="{이름}">'
        f'<span>{학번}</span>'
        '</a>'
    )


def 푸터_html():
    팀 = "".join(팀원_html(이름, 학번, 아이디) for 이름, 학번, 아이디 in 팀원_목록)
    지도 = (
        '<iframe class="바닥글-지도" '
        'title="Street address map" '
        'loading="lazy" '
        'referrerpolicy="no-referrer-when-downgrade" '
        f'src="https://www.google.com/maps?q={quote(학교_주소)}&amp;z=16&amp;output=embed">'
        '</iframe>'
    )
    return (
        '<div class="바닥글">'
        '<div class="바닥글-본문">'
        f'{지도}'
        f'<div class="바닥글-팀">{팀}</div>'
        '<div class="바닥글-깃구역">'
        f'<a class="바닥글-깃" href="{깃허브_주소}" target="_blank" rel="noopener noreferrer" aria-label="GitHub" title="GitHub">{깃허브_아이콘}</a>'
        '<span class="바닥글-저작권">© 2026</span>'
        '</div>'
        '</div>'
        '</div>'
    )


def MVC_말풍선_html():
    행_목록 = [
        ("M", "blue", "Model", "Service", "MVC모델"),
        ("V", "pink", "View", "Streamlit", "MVC뷰"),
        ("C", "green", "Controller", "FastAPI", "MVC컨트롤러"),
    ]
    버블 = "".join(
        f'<div class="mvc-burst-bubble mvc-burst-bubble--{색}">'
        f'<div class="mvc-burst-orb">{글자}</div>'
        '<div class="mvc-burst-body">'
        f'<div class="mvc-burst-title"><b>{이름}</b><span>{기술}</span></div>'
        f'<p>{문구(키)}</p>'
        '</div>'
        '</div>'
        for 글자, 색, 이름, 기술, 키 in 행_목록
    )
    return (
        '<div class="mvc-chip">'
        '<div class="mvc-burst-stage">'
        f'{버블}'
        '</div>'
        '<div class="mvc-burst-trail" aria-hidden="true">'
        '<i></i><i></i><i></i>'
        '</div>'
        '</div>'
    )


공통_시작(야간_선택=True, 홈=True)

st.markdown(머리말_html(), unsafe_allow_html=True)

with st.container(key="module_row"):
    위쪽_카드 = "".join(카드_html(모듈) for 모듈 in 모듈_목록[:3])
    아래쪽_카드 = "".join(카드_html(모듈) for 모듈 in 모듈_목록[3:])
    st.markdown(
        f'<div class="module-grid module-grid--top">{위쪽_카드}</div>'
        f'<div class="module-grid module-grid--bottom">{아래쪽_카드}{faq_카드_html()}</div>',
        unsafe_allow_html=True,
    )

st.markdown(푸터_html(), unsafe_allow_html=True)
st.markdown(MVC_말풍선_html(), unsafe_allow_html=True)

if st.query_params.get("faq") == "1":
    del st.query_params["faq"]
    질문_창_열기()

팀_쿼리 = st.query_params.get("team")
if 팀_쿼리 in {"insight", "systems", "vision"}:
    del st.query_params["team"]
    팀_모달_열기(팀_쿼리)