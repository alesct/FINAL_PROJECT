import csv
import logging
import os
import smtplib
from datetime import datetime
from email.message import EmailMessage
from pathlib import Path

import requests
from dotenv import load_dotenv

load_dotenv()

로그 = logging.getLogger("uvicorn.error")
기록_파일 = Path(__file__).resolve().parents[2] / "data" / "질문_기록.csv"


def 한_줄(글자):
    return " ".join(글자.split())


def 안전_셀(글자):
    return "'" + 글자 if 글자[:1] in ("=", "+", "-", "@") else 글자


def 질문_저장(이름, 이메일, 질문, 언어):
    기록_파일.parent.mkdir(parents=True, exist_ok=True)
    새_파일 = not 기록_파일.exists()
    with 기록_파일.open("a", newline="", encoding="utf-8-sig") as 파일:
        작성기 = csv.writer(파일)
        if 새_파일:
            작성기.writerow(["시각", "이름", "이메일", "언어", "질문"])
        작성기.writerow(
            [datetime.now().isoformat(timespec="seconds"), 안전_셀(이름), 안전_셀(이메일), 언어, 안전_셀(질문)]
        )


def 자동_답변_요청(이름, 이메일, 질문, 언어):
    """n8n 워크플로우에 질문을 넘긴다. n8n이 Gemini 답변을 방문자에게 메일로 보낸다."""
    주소 = os.getenv("N8N_FAQ_WEBHOOK_URL", "").strip()
    if not 주소:
        return False
    try:
        응답 = requests.post(
            주소,
            json={"name": 이름, "email": 이메일, "question": 질문, "language": 언어},
            timeout=10,
        )
        응답.raise_for_status()
    except requests.RequestException as 오류:
        로그.warning("n8n 자동 답변 요청 실패: %s", 오류)
        return False
    return True


def 메일_보내기(이름, 이메일, 질문, 언어):
    보내는_주소 = os.getenv("SMTP_USER", "")
    비밀번호 = os.getenv("SMTP_PASSWORD", "")
    받는_주소 = [주소.strip() for 주소 in os.getenv("FAQ_RECIPIENTS", "").split(",") if 주소.strip()]
    if not (보내는_주소 and 비밀번호 and 받는_주소):
        로그.warning("질문 메일 설정이 비어 있습니다")
        return False
    try:
        메시지 = EmailMessage()
        메시지["Subject"] = f"[분석 노트 질문] {이름}"
        메시지["From"] = 보내는_주소
        메시지["To"] = ", ".join(받는_주소)
        메시지["Reply-To"] = 이메일
        메시지.set_content(f"이름: {이름}\n이메일: {이메일}\n언어: {언어}\n\n{질문}")
        with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=15) as 서버:
            서버.login(보내는_주소, 비밀번호)
            서버.send_message(메시지)
    except (smtplib.SMTPException, OSError, ValueError) as 오류:
        로그.warning("질문 메일 전송 실패: %s", 오류)
        return False
    return True


def 질문_처리(이름, 이메일, 질문, 언어):
    이름 = 한_줄(이름)
    이메일 = 한_줄(이메일)
    질문_저장(이름, 이메일, 질문, 언어)

    # 1순위: n8n 자동 답변 (n8n이 팀에도 BCC로 보냄)
    # 2순위: n8n에 닿지 못하면 기존처럼 팀에게 질문 메일
    자동_답변 = 자동_답변_요청(이름, 이메일, 질문, 언어)
    메일 = True if 자동_답변 else 메일_보내기(이름, 이메일, 질문, 언어)
    return {"저장": True, "메일": 메일, "자동_답변": 자동_답변}
