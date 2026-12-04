"""Streamlit만 실행되는 곳(예: Streamlit Community Cloud)에서 FastAPI 백엔드를 함께 띄운다.

AUTO_BACKEND = "1" 이 설정된 경우에만 동작한다 (Community Cloud에서는 Secrets에 넣는다).
로컬에서 uvicorn을 따로 켜는 경우나 Docker(start.sh)에서는 설정하지 않으므로 아무것도 하지 않는다.
"""
import os
import socket
import subprocess
import sys
import time
from pathlib import Path
from urllib.parse import urlparse

import streamlit as st

프로젝트_폴더 = Path(__file__).resolve().parents[1]
최대_대기_초 = 300  # 첫 실행: CNN·YOLO 모델을 불러오고 타이타닉 모델을 학습하는 시간


def _포트_열림(호스트, 포트):
    try:
        with socket.create_connection((호스트, 포트), timeout=1):
            return True
    except OSError:
        return False


@st.cache_resource(show_spinner=False)
def 백엔드_시작():
    """서버(프로세스)마다 한 번만 실행된다. 백엔드가 응답할 때까지 기다린 뒤 돌아온다."""
    if os.getenv("AUTO_BACKEND", "0") != "1":
        return None

    주소 = urlparse(os.getenv("BACKEND_URL", "http://localhost:8000"))
    포트 = 주소.port or 8000
    if 주소.hostname not in ("localhost", "127.0.0.1") or _포트_열림("127.0.0.1", 포트):
        return None

    프로세스 = subprocess.Popen(
        [sys.executable, "-m", "uvicorn", "backend.main:app", "--host", "127.0.0.1", "--port", str(포트)],
        cwd=프로젝트_폴더,
        env=os.environ.copy(),
    )

    마감 = time.time() + 최대_대기_초
    while time.time() < 마감 and 프로세스.poll() is None:
        if _포트_열림("127.0.0.1", 포트):
            break
        time.sleep(1)
    return 프로세스
