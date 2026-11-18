import base64
from pathlib import Path

import streamlit as st

에셋_폴더 = Path(__file__).resolve().parent / "assets"
로고_파일 = 에셋_폴더 / "kbulogo.png"


def 로고_html():
    if 로고_파일.exists():
        데이터 = base64.b64encode(로고_파일.read_bytes()).decode("ascii")
        return f'<img src="data:image/jpeg;base64,{데이터}" alt="경복대학교">'
    return '<span class="로고-글자">경복대학교</span>'


def 로고_표시():
    st.markdown(
        f'<a class="고정-로고" href="/" target="_self" title="메인 페이지로 이동">{로고_html()}</a>',
        unsafe_allow_html=True,
    )