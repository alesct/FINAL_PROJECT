import streamlit as st
import pandas as pd
import plotly.express as px
import requests

from pathlib import Path

from common import 공통_시작

# ==========================================
# 1. CONFIGURATION
# ==========================================

ROOT_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT_DIR / "data"

TITANIC_PATH = DATA_DIR / "titanic.csv"

API_URL = "http://127.0.0.1:8000/api"


# ==========================================
# 2. THEME & CSS
# ==========================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;500;600&family=Nanum+Myeongjo:wght@700;800&display=swap');

:root {
    --ink: #0E3B43;
    --paper: #EDF2F0;
    --white: #FFFFFF;
    --line: #C9D6D2;
    --accent: #F28E2B;
    --muted: #4F666B;
    --serif: "Nanum Myeongjo", "Noto Serif KR", serif;
    --sans: "IBM Plex Sans KR", "Noto Sans KR", "Malgun Gothic", sans-serif;
}

.stApp {
    background-color: var(--paper);
    background-image:
        linear-gradient(rgba(14, 59, 67, 0.07) 1px, transparent 1px),
        linear-gradient(90deg, rgba(14, 59, 67, 0.07) 1px, transparent 1px);
    background-size: 28px 28px;
    color: var(--ink);
}

html, body, .stApp, .stMarkdown, p, li, label, button, input, textarea,
[data-testid="stMetricLabel"], [data-testid="stCaptionContainer"] {
    font-family: var(--sans);
}

h1, h2, h3, [data-testid="stMetricValue"] {
    font-family: var(--serif);
    font-weight: 800;
    color: var(--ink);
}

header[data-testid="stHeader"] {
    background: transparent;
}

footer, #MainMenu {
    visibility: hidden;
}

.block-container {
    max-width: 1200px;
    padding-top: 2.5rem;
    padding-bottom: 3rem;
}

.hero {
    background: var(--ink);
    padding: 2rem 2.2rem;
    border-radius: 10px 10px 0 0;
    border-top: 5px solid var(--accent);
    color: var(--white);
    margin-bottom: 1.8rem;
}

.hero h1 {
    font-family: var(--serif);
    color: var(--white);
    font-size: clamp(2rem, 4vw, 2.7rem);
    line-height: 1.35;
    margin: 0.45rem 0 0.65rem;
}

.hero p {
    color: #D5E3DF;
    font-size: 0.98rem;
    line-height: 1.75;
    margin-bottom: 0;
}

.section-label {
    color: var(--accent);
    font-size: 0.76rem;
    font-weight: 600;
    letter-spacing: 2px;
}

div[data-testid="stMetric"] {
    background: var(--white);
    padding: 1rem 1.1rem;
    border: 1.5px solid var(--ink);
    border-top: 4px solid var(--accent);
    border-radius: 9px;
}

div[data-testid="stMetricLabel"] {
    color: var(--muted);
}

div[data-testid="stMetricValue"] {
    color: var(--ink);
}

div[data-testid="stTabs"] button {
    color: var(--ink);
    font-family: var(--sans);
    font-weight: 600;
}

div[data-testid="stTabs"] button[aria-selected="true"] {
    color: var(--ink);
    border-bottom-color: var(--accent);
}

div.stButton > button,
div[data-testid="stFormSubmitButton"] > button,
[data-testid="stDownloadButton"] > button {
    background: var(--ink);
    color: var(--white);
    border: 1.5px solid var(--ink);
    border-radius: 7px;
    font-family: var(--sans);
    font-weight: 600;
    transition: background-color 0.2s ease;
}

div.stButton > button:hover,
div[data-testid="stFormSubmitButton"] > button:hover,
[data-testid="stDownloadButton"] > button:hover {
    background: var(--accent);
    border-color: var(--accent);
    color: var(--ink);
}

div[data-testid="stForm"] {
    background: var(--white);
    padding: 1.25rem;
    border: 1.5px solid var(--line);
    border-radius: 9px;
}

[data-testid="stDataFrame"],
[data-testid="stTable"] {
    border: 1px solid var(--line);
    border-radius: 8px;
    overflow: hidden;
}

[data-testid="stAlert"] {
    border-radius: 8px;
}

[data-testid="stSelectbox"],
[data-testid="stNumberInput"] input {
    font-family: var(--sans);
}

hr {
    border-color: var(--line);
}

@media (max-width: 700px) {
    .block-container {
        padding-top: 1.3rem;
        padding-left: 1rem;
        padding-right: 1rem;
    }

    .hero {
        padding: 1.4rem;
    }
}
</style>
""", unsafe_allow_html=True)


# ==========================================
# 3. HELPER FUNCTIONS
# ==========================================

@st.cache_data
def load_titanic_data():
    return pd.read_csv(TITANIC_PATH)


def get_api_data(endpoint):
    try:
        response = requests.get(
            f"{API_URL}{endpoint}",
            timeout=30
        )
        response.raise_for_status()
        return response.json()

    except requests.exceptions.ConnectionError:
        st.error(
            "FastAPI 서버에 연결할 수 없습니다. "
            "백엔드 서버가 실행 중인지 확인해주세요."
        )
    except requests.exceptions.RequestException as e:
        st.error(f"API 요청 오류: {e}")

    return None


# ==========================================
# 4. PAGE HEADER
# ==========================================

st.markdown("""
<div class="hero">
    <div class="section-label">MODULE 02 · DATA INTELLIGENCE</div>
    <h1>데이터 분석 & 머신러닝</h1>
    <p>
        데이터를 탐색하고 패턴을 발견하며
        머신러닝 모델을 통해 결과를 예측합니다.
    </p>
</div>
""", unsafe_allow_html=True)


# ==========================================
# 5. DATASET SELECTION
# ==========================================

dataset = st.radio(
    "분석할 데이터셋을 선택하세요",
    ["타이타닉 분석", "MovieLens 분석"],
    horizontal=True
)

st.divider()


# ==========================================
# 6. TITANIC ANALYSIS
# ==========================================

if dataset == "타이타닉 분석":

    st.markdown(
        '<div class="section-label">DATASET 01</div>',
        unsafe_allow_html=True
    )

    st.header("타이타닉 생존 분석")
    st.caption(
        "승객 데이터를 기반으로 생존 패턴을 탐색하고 "
        "머신러닝 모델의 예측 성능을 비교합니다."
    )

    try:
        titanic = load_titanic_data()

        total_passengers = len(titanic)
        survived = int(titanic["Survived"].sum())
        survival_rate = (
            titanic["Survived"].mean() * 100
        )

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("전체 승객", f"{total_passengers:,}명")
        col2.metric("생존자", f"{survived:,}명")
        col3.metric(
            "사망자",
            f"{total_passengers - survived:,}명"
        )
        col4.metric(
            "생존율",
            f"{survival_rate:.1f}%"
        )

        tab1, tab2, tab3, tab4 = st.tabs([
            "데이터 탐색",
            "모델 비교",
            "생존 예측",
            "테스트 데이터"
        ])

        # ----------------------------------
        # TITANIC EDA
        # ----------------------------------

        with tab1:

            st.subheader("탐색적 데이터 분석 (EDA)")

            left, right = st.columns(2)

            with left:
                survival_counts = (
                    titanic["Survived"]
                    .value_counts()
                    .rename(index={
                        0: "사망",
                        1: "생존"
                    })
                    .reset_index()
                )

                survival_counts.columns = [
                    "생존 여부", "인원"
                ]

                fig = px.pie(
                    survival_counts,
                    names="생존 여부",
                    values="인원",
                    hole=0.55,
                    title="생존 여부 분포"
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

            with right:
                gender_survival = (
                    titanic.groupby(
                        ["Sex", "Survived"]
                    )
                    .size()
                    .reset_index(name="인원")
                )

                gender_survival["Survived"] = (
                    gender_survival["Survived"]
                    .map({0: "사망", 1: "생존"})
                )

                fig = px.bar(
                    gender_survival,
                    x="Sex",
                    y="인원",
                    color="Survived",
                    barmode="group",
                    title="성별 생존 현황",
                    labels={
                        "Sex": "성별",
                        "인원": "승객 수"
                    }
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

            left, right = st.columns(2)

            with left:
                class_survival = (
                    titanic.groupby(
                        ["Pclass", "Survived"]
                    )
                    .size()
                    .reset_index(name="인원")
                )

                class_survival["Survived"] = (
                    class_survival["Survived"]
                    .map({0: "사망", 1: "생존"})
                )

                fig = px.bar(
                    class_survival,
                    x="Pclass",
                    y="인원",
                    color="Survived",
                    barmode="group",
                    title="객실 등급별 생존 현황",
                    labels={
                        "Pclass": "객실 등급",
                        "인원": "승객 수"
                    }
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

            with right:
                fig = px.histogram(
                    titanic,
                    x="Age",
                    color="Survived",
                    nbins=25,
                    barmode="overlay",
                    title="연령별 승객 분포",
                    labels={
                        "Age": "나이",
                        "Survived": "생존 여부"
                    }
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

            st.subheader("승객 데이터")

            gender_filter = st.selectbox(
                "성별 필터",
                ["전체", "male", "female"]
            )

            filtered_data = titanic.copy()

            if gender_filter != "전체":
                filtered_data = filtered_data[
                    filtered_data["Sex"] == gender_filter
                ]

            st.dataframe(
                filtered_data,
                use_container_width=True,
                hide_index=True
            )

        # ----------------------------------
        # MODEL COMPARISON
        # ----------------------------------

        with tab2:

            st.subheader("머신러닝 모델 성능 비교")

            if st.button(
                "모델 분석 결과 불러오기",
                key="titanic_models"
            ):
                st.session_state["titanic_results"] = (
                    get_api_data("/titanic/models")
                )

            results = st.session_state.get(
                "titanic_results"
            )

            if results:

                model_df = pd.DataFrame(
                    results["model_comparison"]
                )

                st.dataframe(
                    model_df,
                    use_container_width=True,
                    hide_index=True
                )

                st.success(
                    f"최고 성능 모델: {results['best_model']}"
                )

                st.subheader("최고 모델 평가 지표")

                evaluation = results["evaluation"]

                metric_cols = st.columns(3)

                metrics = [
                    ("Accuracy", "정확도"),
                    ("Precision", "정밀도"),
                    ("Recall", "재현율"),
                    ("F1-score", "F1 점수"),
                    ("AUROC", "AUROC"),
                    ("PR-AUC", "PR-AUC")
                ]

                for i, (key, label) in enumerate(metrics):
                    if key in evaluation:
                        metric_cols[i % 3].metric(
                            label,
                            f"{evaluation[key]:.4f}"
                        )

                if "confusion_matrix" in results:

                    st.subheader("혼동 행렬")

                    cm = pd.DataFrame(
                        results["confusion_matrix"],
                        index=["실제 사망", "실제 생존"],
                        columns=["예측 사망", "예측 생존"]
                    )

                    st.dataframe(cm)

            else:
                st.info(
                    "버튼을 눌러 모델 분석 결과를 불러오세요."
                )

        # ----------------------------------
        # SURVIVAL PREDICTION
        # ----------------------------------

        with tab3:

            st.subheader("승객 생존 예측")

            st.write(
                "승객 정보를 입력하면 머신러닝 모델이 "
                "생존 가능성을 예측합니다."
            )

            with st.form("titanic_prediction_form"):

                col1, col2, col3 = st.columns(3)

                with col1:
                    pclass = st.selectbox(
                        "객실 등급",
                        [1, 2, 3]
                    )

                with col2:
                    age = st.number_input(
                        "나이",
                        min_value=0,
                        max_value=100,
                        value=18,
                        step=1,
                        format="%d"
                    )

                with col3:
                    sex = st.selectbox(
                        "성별",
                        ["male", "female"]
                    )

                submitted = st.form_submit_button(
                    "생존 여부 예측하기"
                )

            if submitted:

                try:
                    response = requests.post(
                        f"{API_URL}/titanic",
                        data={
                            "pclass": pclass,
                            "age": age,
                            "sex": sex
                        },
                        timeout=30
                    )

                    response.raise_for_status()
                    prediction = response.json()

                    if prediction["survived"]:
                        st.success(
                            "생존 예측 결과: 생존"
                        )
                    else:
                        st.error(
                            "생존 예측 결과: 사망"
                        )

                    st.metric(
                        "예측 신뢰도",
                        f"{prediction['probability']:.2f}%"
                    )

                    st.write(prediction["result"])

                except requests.exceptions.RequestException as e:
                    st.error(f"예측 요청 오류: {e}")

        # ----------------------------------
        # TEST DATASET PREDICTIONS
        # ----------------------------------

        with tab4:

            st.subheader("테스트 데이터 예측 결과")

            if st.button(
                "테스트 데이터 예측 불러오기",
                key="titanic_test"
            ):
                st.session_state["titanic_test"] = (
                    get_api_data("/titanic/models")
                )

            test_results = st.session_state.get(
                "titanic_test"
            )

            if test_results:

                test_df = pd.DataFrame(
                    test_results["test_predictions"]
                )

                st.dataframe(
                    test_df,
                    use_container_width=True,
                    hide_index=True
                )

                st.download_button(
                    "CSV 파일 다운로드",
                    data=test_df.to_csv(
                        index=False
                    ).encode("utf-8-sig"),
                    file_name="titanic_predictions.csv",
                    mime="text/csv"
                )

    except FileNotFoundError:
        st.error(
            "Titanic 데이터셋을 찾을 수 없습니다. "
            "data/titanic.csv 파일을 확인해주세요."
        )


# ==========================================
# 7. MOVIELENS ANALYSIS
# ==========================================

else:

    st.markdown(
        '<div class="section-label">DATASET 02</div>',
        unsafe_allow_html=True
    )

    st.header("MovieLens 영화 평점 분석")

    st.caption(
        "사용자 평점과 영화 장르 데이터를 분석하고 "
        "머신러닝으로 영화 평점을 예측합니다."
    )

    tab1, tab2 = st.tabs([
        "데이터 탐색",
        "평점 예측 모델"
    ])

    # ----------------------------------
    # MOVIELENS EDA
    # ----------------------------------

    with tab1:

        st.subheader("MovieLens 데이터 분석")

        if st.button(
            "MovieLens 데이터 분석 불러오기",
            key="movielens_eda"
        ):
            st.session_state["movielens_eda"] = (
                get_api_data("/movielens/eda")
            )

        eda = st.session_state.get("movielens_eda")

        if eda:

            col1, col2, col3, col4 = st.columns(4)

            col1.metric(
                "전체 영화",
                f"{eda['total_movies']:,}편"
            )

            col2.metric(
                "전체 평점",
                f"{eda['total_ratings']:,}개"
            )

            col3.metric(
                "전체 사용자",
                f"{eda['total_users']:,}명"
            )

            col4.metric(
                "평균 평점",
                f"{eda['average_rating']:.2f}"
            )

            left, right = st.columns(2)

            with left:

                rating_df = pd.DataFrame(
                    eda["rating_distribution"]
                )

                fig = px.bar(
                    rating_df,
                    x="Rating",
                    y="Count",
                    title="평점 분포",
                    labels={
                        "Rating": "평점",
                        "Count": "평가 수"
                    }
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

            with right:

                genre_df = pd.DataFrame(
                    eda["genre_counts"]
                )

                genre_df = genre_df.sort_values(
                    "Count",
                    ascending=True
                )

                fig = px.bar(
                    genre_df,
                    x="Count",
                    y="Genres",
                    orientation="h",
                    title="영화 장르별 분포",
                    labels={
                        "Genres": "장르",
                        "Count": "영화 수"
                    }
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

            st.subheader("평점이 높은 영화 TOP 10")

            top_movies = pd.DataFrame(
                eda["top_movies"]
            )

            st.dataframe(
                top_movies,
                use_container_width=True,
                hide_index=True
            )

        else:
            st.info(
                "버튼을 눌러 MovieLens 분석 결과를 불러오세요."
            )

    # ----------------------------------
    # MOVIELENS MODEL
    # ----------------------------------

    with tab2:

        st.subheader("영화 평점 예측 모델")

        st.write(
            "Ridge Regression을 사용하여 "
            "사용자와 영화 특성에 따른 평점을 예측합니다."
        )

        if st.button(
            "예측 모델 실행하기",
            key="movielens_model"
        ):
            st.session_state["movielens_model"] = (
                get_api_data("/movielens/model")
            )

        model = st.session_state.get(
            "movielens_model"
        )

        if model:

            st.success(
                f"사용 모델: {model['model_name']}"
            )

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "MAE",
                f"{model['mae']:.4f}"
            )

            col2.metric(
                "RMSE",
                f"{model['rmse']:.4f}"
            )

            col3.metric(
                "R² Score",
                f"{model['r2']:.4f}"
            )

            col1, col2 = st.columns(2)

            col1.metric(
                "학습 데이터",
                f"{model['training_samples']:,}"
            )

            col2.metric(
                "테스트 데이터",
                f"{model['testing_samples']:,}"
            )

            comparison = pd.DataFrame(
                model["predictions"]
            )

            fig = px.scatter(
                comparison,
                x="Actual Rating",
                y="Predicted Rating",
                title="실제 평점 vs 예측 평점",
                labels={
                    "Actual Rating": "실제 평점",
                    "Predicted Rating": "예측 평점"
                }
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            st.subheader("예측 결과 비교")

            st.dataframe(
                comparison,
                use_container_width=True,
                hide_index=True
            )

        else:
            st.info(
                "버튼을 눌러 Ridge Regression 모델을 실행하세요."
            )


# ==========================================
# 8. FOOTER
# ==========================================

st.divider()

st.caption(
    "경복대학교 | 데이터 분석 & 머신러닝 | Module 02"
)


공통_시작(언어_선택=False)