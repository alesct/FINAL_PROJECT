import base64
import mimetypes
import os
from pathlib import Path

import plotly.graph_objects as go
import requests
import streamlit as st


백엔드_주소 = os.getenv("BACKEND_URL", "http://localhost:8000")
탐지_주소 = f"{백엔드_주소}/yolo/predict"
샘플_폴더 = Path(__file__).resolve().parents[2] / "data" / "sample_images" / "yolo"
스타일_파일 = Path(__file__).resolve().parents[1] / "assets" / "style.css"
허용_확장자 = ["jpg", "jpeg", "png", "webp"]
요청_제한_시간 = 60

from common import 로고_표시, 공통_시작, 공통_푸터_표시
from common import 문구, 언어_선택_표시, 페이지_설정
from translation import 번역표

# 백엔드 오류 메시지(detail)는 그대로 받고, 화면에 보일 때만 번역한다. 모르는 메시지는 그대로 둔다.
오류_문구 = {
    "빈 파일입니다.": "YOLO_빈파일",
    "이미지 파일을 읽을 수 없습니다. JPG, PNG, WEBP 파일인지 확인해 주세요.": "YOLO_이미지읽기오류",
    "파일이 너무 큽니다. 10MB 이하만 올릴 수 있습니다.": "YOLO_파일과다",
}

페이지_설정("YOLO_제목", layout="wide")

언어_선택_표시()


def 물체_이름(영문, 원래_라벨):
    """화면에 보일 물체 이름. 모델의 원래 영문 이름(영문_라벨)으로 찾고, 표에 없으면 백엔드 라벨을 그대로 쓴다."""
    키 = f"YOLO_객체_{영문}"
    return 문구(키) if 키 in 번역표 else 원래_라벨


def 표시용_개수(결과):
    """백엔드의 개수(한국어 라벨 → 개수)를 순서와 개수는 그대로 두고 이름만 화면 언어로 바꾼다."""
    영문_찾기 = {항목["라벨"]: 항목["영문_라벨"] for 항목 in 결과["탐지"]}
    return {물체_이름(영문_찾기.get(라벨, 라벨), 라벨): 개수 for 라벨, 개수 in 결과["개수"].items()}


def 스타일_적용():
    if 스타일_파일.exists():
        css = 스타일_파일.read_text(encoding="utf-8")
        st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)


def 샘플_목록():
    if not 샘플_폴더.exists():
        return []
    return sorted(
        경로 for 경로 in 샘플_폴더.iterdir()
        if 경로.suffix.lower().lstrip(".") in 허용_확장자
    )


def 탐지_실행(파일이름, 바이트, 신뢰도):
    형식 = mimetypes.guess_type(파일이름)[0] or "application/octet-stream"
    try:
        응답 = requests.post(
            탐지_주소,
            files={"file": (파일이름, 바이트, 형식)},
            params={"conf": 신뢰도},
            timeout=요청_제한_시간,
        )
    except requests.ConnectionError:
        st.error(문구("공통_연결오류"))
        return None
    except requests.Timeout:
        st.error(문구("공통_시간초과"))
        return None

    if 응답.status_code != 200:
        try:
            상세 = 응답.json().get("detail", 문구("공통_알수없는오류"))
        except ValueError:
            상세 = 문구("공통_알수없는오류")
        if isinstance(상세, str) and 상세 in 오류_문구:
            상세 = 문구(오류_문구[상세])
        st.error(문구("YOLO_탐지실패", 코드=응답.status_code, 상세=상세))
        return None

    return 응답.json()


def 개수_그래프(개수):
    정렬 = sorted(개수.items(), key=lambda 항목: 항목[1], reverse=True)
    그림 = go.Figure(
        go.Bar(
            x=[값 for _, 값 in 정렬],
            y=[이름 for 이름, _ in 정렬],
            orientation="h",
            marker_color="#F28E2B",
        )
    )
    그림.update_layout(
        yaxis=dict(autorange="reversed"),
        xaxis_title=문구("YOLO_개수축"),
        margin=dict(l=0, r=0, t=10, b=0),
        height=max(200, 40 * len(정렬) + 60),
    )
    return 그림


@st.dialog(문구("YOLO_결과제목"), width="large")
def 결과_창(결과, 파일이름, 신뢰도):
    st.image(
        base64.b64decode(결과["주석_이미지"]),
        caption=문구("YOLO_이미지캡션", 파일=파일이름, 기준=f"{신뢰도:.2f}"),
        use_container_width=True,
    )

    왼쪽, 가운데, 오른쪽 = st.columns(3)
    왼쪽.metric(문구("YOLO_찾은물체"), 문구("YOLO_개수값", 개수=결과['총_개수']))
    가운데.metric(문구("YOLO_물체종류"), 문구("YOLO_종류값", 개수=len(결과['개수'])))
    오른쪽.metric(문구("YOLO_신뢰도기준"), f"{신뢰도:.2f}")

    if 결과["총_개수"] == 0:
        st.info(문구("YOLO_탐지없음"))
        return

    탭_개수, 탭_목록 = st.tabs([문구("YOLO_탭개수"), 문구("YOLO_탭목록")])

    with 탭_개수:
        st.plotly_chart(개수_그래프(표시용_개수(결과)), use_container_width=True)

    with 탭_목록:
        st.dataframe(
            [{문구("YOLO_물체열"): 물체_이름(항목["영문_라벨"], 항목["라벨"]), 문구("YOLO_신뢰도열"): f"{항목['신뢰도']:.1%}"} for 항목 in 결과["탐지"]],
            use_container_width=True,
            hide_index=True,
        )


스타일_적용()

st.title(문구("YOLO_제목"))
st.caption(문구("YOLO_설명"))

왼쪽, 오른쪽 = st.columns([1, 1], gap="large")

파일이름 = None
바이트 = None

with 왼쪽:
    방식 = st.radio(문구("YOLO_선택방법"), ["YOLO_샘플이미지", "YOLO_직접업로드"], format_func=문구, horizontal=True)

    if 방식 == "YOLO_직접업로드":
        업로드 = st.file_uploader(문구("YOLO_업로드안내"), type=허용_확장자)
        if 업로드 is not None:
            파일이름 = 업로드.name
            바이트 = 업로드.getvalue()
    else:
        샘플들 = 샘플_목록()
        if not 샘플들:
            st.info(문구("YOLO_샘플없음"))
        else:
            선택 = st.selectbox(문구("YOLO_샘플이미지"), 샘플들, format_func=lambda 경로: 경로.name)
            파일이름 = 선택.name
            바이트 = 선택.read_bytes()

    신뢰도 = st.slider(
        문구("YOLO_신뢰도기준"),
        min_value=0.05,
        max_value=0.95,
        value=0.25,
        step=0.05,
        help=문구("YOLO_신뢰도도움말"),
    )

    실행 = st.button(문구("YOLO_탐지하기"), type="primary", disabled=not 바이트)

    if "최근_탐지" in st.session_state:
        if st.button(문구("YOLO_다시보기")):
            최근 = st.session_state["최근_탐지"]
            결과_창(최근["결과"], 최근["파일이름"], 최근["신뢰도"])

with 오른쪽:
    if 바이트:
        st.image(바이트, caption=파일이름, use_container_width=True)
    else:
        st.info(문구("YOLO_미리보기안내"))

if 실행 and 바이트:
    with st.spinner(문구("YOLO_탐지중")):
        결과 = 탐지_실행(파일이름, 바이트, 신뢰도)
    if 결과:
        st.session_state["최근_탐지"] = {"결과": 결과, "파일이름": 파일이름, "신뢰도": 신뢰도}
        결과_창(결과, 파일이름, 신뢰도)
        
        
로고_표시()
공통_푸터_표시()
공통_시작(언어_선택=False)