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

st.set_page_config(page_title="YOLO 객체 탐지", layout="wide")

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
        st.error(f"탐지에 실패했습니다 ({응답.status_code}): {상세}")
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
        xaxis_title="개수",
        margin=dict(l=0, r=0, t=10, b=0),
        height=max(200, 40 * len(정렬) + 60),
    )
    return 그림


@st.dialog("탐지 결과", width="large")
def 결과_창(결과, 파일이름, 신뢰도):
    st.image(
        base64.b64decode(결과["주석_이미지"]),
        caption=f"{파일이름} (신뢰도 기준 {신뢰도:.2f})",
        use_container_width=True,
    )

    왼쪽, 가운데, 오른쪽 = st.columns(3)
    왼쪽.metric("찾은 물체", f"{결과['총_개수']}개")
    가운데.metric("물체 종류", f"{len(결과['개수'])}가지")
    오른쪽.metric("신뢰도 기준", f"{신뢰도:.2f}")

    if 결과["총_개수"] == 0:
        st.info("탐지된 물체가 없습니다. 신뢰도 기준을 낮춰 보세요.")
        return

    탭_개수, 탭_목록 = st.tabs(["종류별 개수", "탐지 목록"])

    with 탭_개수:
        st.plotly_chart(개수_그래프(결과["개수"]), use_container_width=True)

    with 탭_목록:
        st.dataframe(
            [{"물체": 항목["라벨"], "신뢰도": f"{항목['신뢰도']:.1%}"} for 항목 in 결과["탐지"]],
            use_container_width=True,
            hide_index=True,
        )


스타일_적용()
공통_시작(언어_선택=False, 야간_선택=True)
st.title("YOLO 객체 탐지")
st.caption("YOLOv8n은 사진 한 장에서 여러 물체를 찾아 상자로 표시합니다.")

왼쪽, 오른쪽 = st.columns([1, 1], gap="large")

파일이름 = None
바이트 = None

with 왼쪽:
    방식 = st.radio("이미지 선택 방법", ["샘플 이미지", "직접 업로드"], horizontal=True)

    if 방식 == "직접 업로드":
        업로드 = st.file_uploader("여러 물체가 있는 사진을 올려 주세요", type=허용_확장자)
        if 업로드 is not None:
            파일이름 = 업로드.name
            바이트 = 업로드.getvalue()
    else:
        샘플들 = 샘플_목록()
        if not 샘플들:
            st.info("data/sample_images/yolo/ 폴더에 샘플 이미지가 없습니다.")
        else:
            선택 = st.selectbox("샘플 이미지", 샘플들, format_func=lambda 경로: 경로.name)
            파일이름 = 선택.name
            바이트 = 선택.read_bytes()

    신뢰도 = st.slider(
        "신뢰도 기준",
        min_value=0.05,
        max_value=0.95,
        value=0.25,
        step=0.05,
        help="값이 낮을수록 더 많은 상자가 그려지고, 높을수록 확실한 것만 남습니다.",
    )

    실행 = st.button("탐지하기", type="primary", disabled=not 바이트)

    if "최근_탐지" in st.session_state:
        if st.button("마지막 결과 다시 보기"):
            최근 = st.session_state["최근_탐지"]
            결과_창(최근["결과"], 최근["파일이름"], 최근["신뢰도"])

with 오른쪽:
    if 바이트:
        st.image(바이트, caption=파일이름, use_container_width=True)
    else:
        st.info("왼쪽에서 사진을 고르면 여기에 미리보기가 나타납니다.")

if 실행 and 바이트:
    with st.spinner("물체를 찾는 중입니다..."):
        결과 = 탐지_실행(파일이름, 바이트, 신뢰도)
    if 결과:
        st.session_state["최근_탐지"] = {"결과": 결과, "파일이름": 파일이름, "신뢰도": 신뢰도}
        결과_창(결과, 파일이름, 신뢰도)
        
        
로고_표시()
공통_푸터_표시()
