import mimetypes
import os
from pathlib import Path

import numpy as np
import plotly.graph_objects as go
import requests
import streamlit as st


백엔드_주소 = os.getenv("BACKEND_URL", "http://localhost:8000")
예측_주소 = f"{백엔드_주소}/cnn/predict"
샘플_폴더 = Path(__file__).resolve().parents[2] / "data" / "sample_images"
스타일_파일 = Path(__file__).resolve().parents[1] / "assets" / "style.css"
허용_확장자 = ["jpg", "jpeg", "png", "webp"]
요청_제한_시간 = 30

from common import 로고_표시, 공통_시작, 공통_푸터_표시
from common import 문구, 언어_선택_표시, 페이지_설정

# 백엔드가 돌려주는 원래 라벨(한국어)과 오류 메시지는 그대로 두고, 화면에 보일 때만 번역한다.
라벨_문구 = {"강아지": "CNN_강아지", "고양이": "CNN_고양이", "불확실": "CNN_불확실"}
오류_문구 = {
    "빈 파일입니다.": "CNN_빈파일",
    "이미지 파일을 읽을 수 없습니다. JPG, PNG, WEBP 파일인지 확인해 주세요.": "CNN_이미지읽기오류",
    "파일이 너무 큽니다. 10MB 이하만 올릴 수 있습니다.": "CNN_파일과다",
}

페이지_설정("CNN_제목", layout="wide")

언어_선택_표시()


def 라벨_표시(라벨):
    return 문구(라벨_문구[라벨]) if 라벨 in 라벨_문구 else 라벨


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


def 분류_실행(파일이름, 바이트):
    형식 = mimetypes.guess_type(파일이름)[0] or "application/octet-stream"
    try:
        응답 = requests.post(
            예측_주소,
            files={"file": (파일이름, 바이트, 형식)},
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
        st.error(문구("CNN_분류실패", 코드=응답.status_code, 상세=상세))
        return None

    return 응답.json()


def 열지도_그리기(열지도):
    값 = np.array(열지도)
    그림 = go.Figure(data=[go.Surface(z=값, colorscale="Viridis", showscale=False)])
    그림.update_layout(
        scene=dict(
            xaxis_title=문구("CNN_가로"),
            yaxis_title=문구("CNN_세로"),
            zaxis_title=문구("CNN_집중도"),
            yaxis=dict(autorange="reversed"),
        ),
        margin=dict(l=0, r=0, t=10, b=0),
        height=420,
    )
    return 그림


@st.dialog(문구("CNN_결과제목"), width="large")
def 결과_창(결과, 파일이름, 바이트):
    사진칸, 내용칸 = st.columns([1, 1], gap="large")

    with 사진칸:
        st.image(바이트, caption=파일이름, use_container_width=True)

    with 내용칸:
        if 결과["라벨"] == "불확실":
            st.warning(문구("CNN_불확실안내"))

        왼쪽, 오른쪽 = st.columns(2)
        왼쪽.metric(문구("CNN_판정"), 라벨_표시(결과["라벨"]))
        오른쪽.metric(문구("CNN_신뢰도"), f"{결과['신뢰도']:.1%}")

        탭_점수, 탭_상위, 탭_열지도 = st.tabs([문구("CNN_탭점수"), 문구("CNN_탭상위"), 문구("CNN_탭열지도")])

        with 탭_점수:
            for 이름, 점수 in 결과["그룹_점수"].items():
                st.progress(min(max(점수, 0.0), 1.0), text=f"{라벨_표시(이름)} {점수:.1%}")

        with 탭_상위:
            for 항목 in 결과["상위5"]:
                st.progress(
                    min(max(항목["확률"], 0.0), 1.0),
                    text=f"{항목['라벨']} {항목['확률']:.1%}",
                )

        with 탭_열지도:
            if 결과.get("열지도"):
                st.plotly_chart(열지도_그리기(결과["열지도"]), use_container_width=True)
                st.caption(문구("CNN_열지도설명"))
            else:
                st.info(문구("CNN_열지도없음"))

스타일_적용()

st.title(문구("CNN_제목"))
st.caption(문구("CNN_설명"))

왼쪽, 오른쪽 = st.columns([1, 1], gap="large")

파일이름 = None
바이트 = None

with 왼쪽:
    방식 = st.radio(문구("CNN_선택방법"), ["CNN_샘플이미지", "CNN_직접업로드"], format_func=문구, horizontal=True)

    if 방식 == "CNN_직접업로드":
        업로드 = st.file_uploader(문구("CNN_업로드안내"), type=허용_확장자)
        if 업로드 is not None:
            파일이름 = 업로드.name
            바이트 = 업로드.getvalue()
    else:
        샘플들 = 샘플_목록()
        if not 샘플들:
            st.info(문구("CNN_샘플없음"))
        else:
            선택 = st.selectbox(문구("CNN_샘플이미지"), 샘플들, format_func=lambda 경로: 경로.name)
            파일이름 = 선택.name
            바이트 = 선택.read_bytes()

    실행 = st.button(문구("CNN_분류하기"), type="primary", disabled=not 바이트)

    if "최근_분류" in st.session_state and "바이트" in st.session_state["최근_분류"]:
        if st.button(문구("CNN_다시보기")):
            최근 = st.session_state["최근_분류"]
            결과_창(최근["결과"], 최근["파일이름"], 최근["바이트"])

with 오른쪽:
    if 바이트:
        st.image(바이트, caption=파일이름, use_container_width=True)
    else:
        st.info(문구("CNN_미리보기안내"))

if 실행 and 바이트:
    with st.spinner(문구("CNN_분석중")):
        결과 = 분류_실행(파일이름, 바이트)
    if 결과:
        st.session_state["최근_분류"] = {"결과": 결과, "파일이름": 파일이름, "바이트": 바이트}
        결과_창(결과, 파일이름, 바이트)
        

로고_표시()
공통_푸터_표시()
공통_시작(언어_선택=False)