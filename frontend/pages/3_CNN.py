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

st.set_page_config(page_title="CNN 이미지 분류", layout="wide")

from common import 로고_표시, 공통_시작, 공통_푸터_표시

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
        st.error("백엔드 서버에 연결할 수 없습니다. 서버가 켜져 있는지 확인해 주세요.")
        return None
    except requests.Timeout:
        st.error("서버 응답이 너무 오래 걸립니다. 잠시 후 다시 시도해 주세요.")
        return None

    if 응답.status_code != 200:
        try:
            상세 = 응답.json().get("detail", "알 수 없는 오류")
        except ValueError:
            상세 = "알 수 없는 오류"
        st.error(f"분류에 실패했습니다 ({응답.status_code}): {상세}")
        return None

    return 응답.json()


def 열지도_그리기(열지도):
    값 = np.array(열지도)
    그림 = go.Figure(data=[go.Surface(z=값, colorscale="Viridis", showscale=False)])
    그림.update_layout(
        scene=dict(
            xaxis_title="가로",
            yaxis_title="세로",
            zaxis_title="집중도",
            yaxis=dict(autorange="reversed"),
        ),
        margin=dict(l=0, r=0, t=10, b=0),
        height=420,
    )
    return 그림


@st.dialog("분류 결과", width="large")
def 결과_창(결과, 파일이름, 바이트):
    사진칸, 내용칸 = st.columns([1, 1], gap="large")

    with 사진칸:
        st.image(바이트, caption=파일이름, use_container_width=True)

    with 내용칸:
        if 결과["라벨"] == "불확실":
            st.warning("강아지인지 고양이인지 판단하기 어려운 사진입니다.")

        왼쪽, 오른쪽 = st.columns(2)
        왼쪽.metric("판정", 결과["라벨"])
        오른쪽.metric("신뢰도", f"{결과['신뢰도']:.1%}")

        탭_점수, 탭_상위, 탭_열지도 = st.tabs(["그룹별 점수", "ImageNet 상위 5개", "모델이 주목한 곳"])

        with 탭_점수:
            for 이름, 점수 in 결과["그룹_점수"].items():
                st.progress(min(max(점수, 0.0), 1.0), text=f"{이름} {점수:.1%}")

        with 탭_상위:
            for 항목 in 결과["상위5"]:
                st.progress(
                    min(max(항목["확률"], 0.0), 1.0),
                    text=f"{항목['라벨']} {항목['확률']:.1%}",
                )

        with 탭_열지도:
            if 결과.get("열지도"):
                st.plotly_chart(열지도_그리기(결과["열지도"]), use_container_width=True)
                st.caption("가로와 세로는 사진 위의 위치이고, 높이는 모델이 그 위치를 얼마나 근거로 삼았는지를 나타냅니다.")
            else:
                st.info("열지도 데이터가 없습니다.")

스타일_적용()
공통_시작(언어_선택=False, 야간_선택=True)

st.title("CNN 이미지 분류")
st.caption("ResNet-18은 사진 한 장을 보고 라벨 하나를 돌려줍니다.")

왼쪽, 오른쪽 = st.columns([1, 1], gap="large")

파일이름 = None
바이트 = None

with 왼쪽:
    방식 = st.radio("이미지 선택 방법", ["샘플 이미지", "직접 업로드"], horizontal=True)

    if 방식 == "직접 업로드":
        업로드 = st.file_uploader("강아지 또는 고양이 사진을 올려 주세요", type=허용_확장자)
        if 업로드 is not None:
            파일이름 = 업로드.name
            바이트 = 업로드.getvalue()
    else:
        샘플들 = 샘플_목록()
        if not 샘플들:
            st.info("data/sample_images/ 폴더에 샘플 이미지가 없습니다.")
        else:
            선택 = st.selectbox("샘플 이미지", 샘플들, format_func=lambda 경로: 경로.name)
            파일이름 = 선택.name
            바이트 = 선택.read_bytes()

    실행 = st.button("분류하기", type="primary", disabled=not 바이트)

    if "최근_분류" in st.session_state and "바이트" in st.session_state["최근_분류"]:
        if st.button("마지막 결과 다시 보기"):
            최근 = st.session_state["최근_분류"]
            결과_창(최근["결과"], 최근["파일이름"], 최근["바이트"])

with 오른쪽:
    if 바이트:
        st.image(바이트, caption=파일이름, use_container_width=True)
    else:
        st.info("왼쪽에서 사진을 고르면 여기에 미리보기가 나타납니다.")

if 실행 and 바이트:
    with st.spinner("분석 중입니다..."):
        결과 = 분류_실행(파일이름, 바이트)
    if 결과:
        st.session_state["최근_분류"] = {"결과": 결과, "파일이름": 파일이름, "바이트": 바이트}
        결과_창(결과, 파일이름, 바이트)
        

로고_표시()
공통_푸터_표시()