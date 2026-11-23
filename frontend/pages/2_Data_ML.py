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

/* BUTTON STYLE */
div.stButton > button,
div[data-testid="stFormSubmitButton"] > button,
div[data-testid="stDownloadButton"] > button {
    background-color: var(--ink) !important;
    color: var(--white) !important;
    border: 1.5px solid var(--ink) !important;
    border-radius: 7px;
    font-family: var(--sans);
    font-weight: 600;
    transition: all 0.2s ease;
}

/* BUTTON TEXT */
div.stButton > button p,
div[data-testid="stFormSubmitButton"] > button p,
div[data-testid="stDownloadButton"] > button p {
    color: var(--white) !important;
}

/* BUTTON HOVER */
div.stButton > button:hover,
div[data-testid="stFormSubmitButton"] > button:hover,
div[data-testid="stDownloadButton"] > button:hover {
    background-color: var(--accent) !important;
    border-color: var(--accent) !important;
    color: var(--white) !important;
}

/* BUTTON TEXT HOVER */
div.stButton > button:hover p,
div[data-testid="stFormSubmitButton"] > button:hover p,
div[data-testid="stDownloadButton"] > button:hover p {
    color: var(--white) !important;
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

        tab1, tab2, tab3= st.tabs([
            "데이터 탐색",
            "모델 비교",
            "생존 예측"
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

                with st.expander("차트 해석 보기"):
                    st.info("전체 승객 중 사망자는 61.6%, 생존자는 38.4%로 나타났습니다. 생존자보다 사망자가 더 많았습니다.")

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

                with st.expander("차트 해석 보기"):
                    st.info("여성 승객은 생존자가 사망자보다 많았지만, 남성 승객은 사망자가 생존자보다 훨씬 많았습니다. 성별에 따라 생존 결과에 큰 차이가 나타났습니다.")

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

                with st.expander("차트 해석 보기"):
                    st.info("3등석 승객의 사망자 수가 가장 많았습니다. 1등석 승객은 생존자가 사망자보다 많았으며, 객실 등급에 따라 생존 결과에 차이가 나타났습니다.")

            with right:
                age_survival = titanic.copy()
                age_survival["Age Group"] = pd.cut(
                    age_survival["Age"],
                    bins=[0, 10, 20, 30, 40, 50, 60, 70, 80],
                    labels=["0-10", "10-20", "20-30", "30-40", "40-50", "50-60", "60-70", "70-80"]
                )

                age_survival = age_survival.groupby(
                    ["Age Group", "Survived"],
                    observed=False
                ).size().reset_index(name="인원")

                age_survival["Survived"] = age_survival["Survived"].map({
                    0: "사망",
                    1: "생존"
                })

                fig = px.line(
                    age_survival,
                    x="Age Group",
                    y="인원",
                    color="Survived",
                    markers=True,
                    title="연령대별 생존 및 사망 승객 수",
                    labels={
                        "Age Group": "연령대",
                        "인원": "승객 수",
                        "Survived": "생존 여부"
                    },
                    color_discrete_map={
                        "사망": "#0066CC",
                        "생존": "#80C4FF"
                    }
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

                with st.expander("차트 해석 보기"):
                    st.info("승객은 주로 20~40대 연령대에 분포했습니다. 다양한 연령대의 승객이 탑승했으며, 연령에 따른 생존 패턴을 추가적으로 분석할 수 있습니다.")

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

            if "titanic_results" not in st.session_state:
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

                    prediction = response.json()
                    probability = prediction["probability"]

                    # ----------------------------------
                    # PREDICTION RESULT
                    # ----------------------------------

                    st.markdown("##### 예측 결과")

                    result_color = "#2E7D32" if prediction["survived"] else "#D32F2F"
                    result_bg = "#EAF5EC" if prediction["survived"] else "#FDECEC"
                    result_title = "생존" if prediction["survived"] else "생존하지 못함"
                    result_message = "생존할 것으로 예측되었습니다." if prediction["survived"] else "생존하지 못할 것으로 예측되었습니다."

                    col1, col2 = st.columns([1, 1], gap="medium")

                    with col1:
                        st.markdown(
                            f"""
                            <div style="
                                background-color:{result_bg};
                                border-left:6px solid {result_color};
                                border-radius:12px;
                                padding:20px 25px;
                                height:160px;
                                box-sizing:border-box;
                                display:flex;
                                flex-direction:column;
                                justify-content:center;
                            ">
                                <div style="color:{result_color};font-size:12px;font-weight:600;margin-bottom:8px;">
                                    생존 예측 결과
                                </div>
                                <div style="color:{result_color};font-size:28px;font-weight:800;margin-bottom:8px;">
                                    {result_title}
                                </div>
                                <div style="color:#0E3B43;font-size:14px;">
                                    {result_message}
                                </div>
                            </div>
                            """,
                            unsafe_allow_html=True
                        )

                        st.markdown(
                            """
                            <div style="margin-top:15px;margin-bottom:30px;color:#78949A;font-size:12px;">
                                예측 결과는 입력된 승객 정보와 학습된 머신러닝 모델을 기반으로 합니다.
                            </div>
                            """,
                            unsafe_allow_html=True
                        )

                    with col2:
                        st.markdown(
                            f"""
                            <div style="background-color:#FFFFFF;border:1px solid #0E3B43;border-top:3px solid #F28E2B;border-radius:12px;padding:20px 25px;height:160px;box-sizing:border-box;display:flex;flex-direction:column;justify-content:center;">
                                <div style="color:#0E3B43;font-size:12px;margin-bottom:10px;">예측 신뢰도</div>
                                <div style="color:#0E3B43;font-size:32px;font-weight:800;margin-bottom:20px;">{probability:.2f}%</div>
                                <div style="width:100%;height:8px;background-color:#E5EAE8;border-radius:10px;overflow:hidden;">
                                    <div style="width:{min(max(probability, 0), 100)}%;height:100%;background-color:#0E3B43;border-radius:10px;"></div>
                                </div>
                            </div>
                            """,
                            unsafe_allow_html=True
                        )

                except requests.exceptions.RequestException as e:
                    st.error(f"예측 요청 오류: {e}")

        # ----------------------------------
        # TEST DATASET PREDICTIONS
        # ----------------------------------

            st.subheader("테스트 데이터 예측 결과")

            if "titanic_test" not in st.session_state:
                st.session_state["titanic_test"] = get_api_data("/titanic/models")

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

    if "movielens_eda" not in st.session_state:
        st.session_state["movielens_eda"] = get_api_data("/movielens/eda")

    eda = st.session_state.get("movielens_eda")

    if eda:

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("전체 영화", f"{eda['total_movies']:,}편")
        col2.metric("전체 평점", f"{eda['total_ratings']:,}개")
        col3.metric("전체 사용자", f"{eda['total_users']:,}명")
        col4.metric("평균 평점", f"{eda['average_rating']:.2f}")

    else:
        st.info(
            "버튼을 눌러 MovieLens 분석 결과를 불러오세요."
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

            with st.expander("차트 해석 보기"):
                st.info(
                    "영화 평점 분포를 살펴보면 4점 평가가 가장 많았으며, "
                    "5점 평가도 높은 비중을 차지했습니다. "
                    "반면 1점과 2점 평가는 상대적으로 적게 나타났습니다. "
                    "이를 통해 사용자들이 영화에 전반적으로 긍정적인 평가를 "
                    "내리는 경향을 확인할 수 있습니다."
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

            with st.expander("차트 해석 보기"):
                st.info(
                    "영화 장르별 분포를 살펴보면 Drama 장르가 가장 많았으며, "
                    "Comedy가 그 뒤를 이었습니다. Action과 Thriller 장르도 "
                    "비교적 높은 비중을 차지했습니다. 반면 Film-Noir, Fantasy, "
                    "Western 등의 장르는 상대적으로 적은 수의 영화가 포함되어 있습니다."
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

    # ----------------------------------
    # MOVIELENS MODEL
    # ----------------------------------

    with tab2:

        st.subheader("영화 평점 예측 모델")

        st.caption(
            "Ridge Regression을 사용하여 "
            "사용자와 영화 특성에 따른 평점을 예측합니다."
        )

        if "movielens_model" not in st.session_state:
            st.session_state["movielens_model"] = (
                get_api_data("/movielens/model")
            )

        model = st.session_state.get(
            "movielens_model"
        )

        if model:

            col1, col2, col3 = st.columns(3, gap="medium")

            with col1:
                st.metric("MAE", f"{model['mae']:.4f}")

            with col2:
                st.metric("RMSE", f"{model['rmse']:.4f}")

            with col3:
                st.metric("R² Score", f"{model['r2']:.4f}")

            with st.expander("모델 성능 지표 해석 보기"):
                st.info("""
                **MAE (Mean Absolute Error)**  
                실제 평점과 예측 평점의 평균적인 차이를 나타냅니다.
                현재 MAE는 약 0.75점으로, 예측값이 실제 평점과 평균적으로 약 0.75점 차이가 납니다.

                **RMSE (Root Mean Squared Error)**  
                큰 예측 오차에 더 큰 페널티를 부여하는 지표입니다.
                MAE보다 RMSE가 높다는 것은 일부 예측에서 상대적으로 큰 오차가 발생했음을 의미합니다.

                **R² Score**  
                모델이 데이터의 변동성을 얼마나 설명하는지 나타냅니다.
                현재 R² Score는 0.2816으로, 평점 데이터 변동의 약 28.16%를 설명합니다.
                """)

            st.markdown("###### 모델 평가 결과")

            st.write(
                "평균 예측 오차는 약 0.75점이며, "
                "데이터 변동성의 약 28.16%를 설명합니다. "
                "기본적인 평점 예측은 가능하지만, "
                "추가적인 특성이나 다른 모델을 활용한 "
                "성능 개선이 필요합니다."
            )

            st.write("")

            st.subheader("실제 평점과 예측 평점 비교")

            if model["r2"] >= 0.7:
                st.success(
                    "모델의 예측 성능이 우수합니다."
                )

            elif model["r2"] >= 0.4:
                st.warning(
                    "모델이 어느 정도 패턴을 학습했지만 "
                    "예측 성능 개선이 필요합니다."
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
                },
                range_x=[0.5, 5.5],
                range_y=[0.5, 5.5],
                opacity=0.7
            )

            # 이상적인 예측선 (실제값 = 예측값)
            fig.add_shape(
                type="line",
                x0=1,
                y0=1,
                x1=5,
                y1=5,
                line=dict(
                    color="#F28E2B",
                    width=3,
                    dash="dash"
                )
            )

            fig.update_layout(
                height=500,
                plot_bgcolor="#FFFFFF",
                paper_bgcolor="#FFFFFF",
                font=dict(
                    family="IBM Plex Sans KR",
                    color="#0E3B43"
                ),
                title=dict(
                    font=dict(size=20)
                ),
                xaxis=dict(
                    title="실제 평점",
                    range=[0.5, 5.5],
                    tickvals=[1, 2, 3, 4, 5],
                    gridcolor="#E5EAE8",
                    zeroline=False
                ),
                yaxis=dict(
                    title="예측 평점",
                    range=[0.5, 5.5],
                    tickvals=[1, 2, 3, 4, 5],
                    gridcolor="#E5EAE8",
                    zeroline=False
                ),
                margin=dict(
                    l=50,
                    r=30,
                    t=60,
                    b=50
                )
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            st.caption(
                "주황색 점선은 이상적인 예측값을 나타냅니다. "
                "점들이 점선에 가까울수록 예측 정확도가 높습니다."
            )
            st.write("")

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