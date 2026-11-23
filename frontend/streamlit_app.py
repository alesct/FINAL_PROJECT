"""
Streamlit Community Cloud 전용 시작 파일.

Streamlit Cloud는 Streamlit만 실행하고 FastAPI 백엔드는 켜 주지 않는다.
그래서 이 파일이 백엔드를 백그라운드로 먼저 켠 뒤, 기존 홈 화면(app.py)을 그대로 실행한다.
Docker에서는 start.sh가 같은 일을 하므로 이 파일을 쓰지 않는다.
"""
import runpy
import socket
import subprocess
import sys
import time
from pathlib import Path

import streamlit as st

현재_폴더 = Path(__file__).resolve().parent
저장소_폴더 = 현재_폴더.parent
백엔드_포트 = 8000
최대_대기_초 = 180


def 포트_열림(포트):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as 소켓:
        소켓.settimeout(1)
        return 소켓.connect_ex(("127.0.0.1", 포트)) == 0


@st.cache_resource(show_spinner=False)
def 백엔드_시작():
    # 이미 켜져 있으면(예: 로컬에서 uvicorn을 따로 실행 중) 다시 켜지 않는다.
    if 포트_열림(백엔드_포트):
        return "이미 실행 중"

    subprocess.Popen(
        [
            sys.executable, "-m", "uvicorn", "backend.main:app",
            "--host", "127.0.0.1",
            "--port", str(백엔드_포트),
        ],
        cwd=저장소_폴더,
    )

    # torch, YOLO 로딩 때문에 첫 실행은 시간이 걸린다. 준비될 때까지 기다린다.
    for _ in range(최대_대기_초):
        if 포트_열림(백엔드_포트):
            return "시작됨"
        time.sleep(1)
    return "시간 초과"


백엔드_시작()
runpy.run_path(str(현재_폴더 / "app.py"), run_name="__main__")