import streamlit as st
import pandas as pd
import plotly.express as px
import requests

from pathlib import Path

from common import 로고_표시, 공통_시작, 공통_푸터_표시
from common import 문구, 상태_준비

# ==========================================
# 1. CONFIGURATION
# ==========================================

ROOT_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT_DIR / "data"

TITANIC_PATH = DATA_DIR / "titanic.csv"

API_URL = "http://127.0.0.1:8000/api"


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
        st.error(문구("데이터_연결오류"))
    except requests.exceptions.RequestException as e:
        st.error(문구("데이터_API오류", 오류=e))

    return None


# ==========================================
# 4. PAGE HEADER
# ==========================================

# 언어 선택은 홈페이지에서만 한다. 주소(?lang=)와 세션에 저장된 언어를 불러온다.
상태_준비()

st.markdown(f"""
<div class="hero">
    <div class="section-label">MODULE 02 · DATA INTELLIGENCE</div>
    <h1>{문구("데이터_제목")}</h1>
    <p>
        {문구("데이터_설명")}
    </p>
</div>
""", unsafe_allow_html=True)


# ==========================================
# 5. DATASET SELECTION
# ==========================================

dataset = st.radio(
    문구("데이터_데이터셋선택"),
    ["데이터_타이타닉분석", "데이터_무비렌즈분석"],
    format_func=문구,
    horizontal=True
)

st.divider()


# ==========================================
# 6. TITANIC ANALYSIS
# ==========================================

if dataset == "데이터_타이타닉분석":

    st.markdown(
        '<div class="section-label">DATASET 01</div>',
        unsafe_allow_html=True
    )

    st.header(문구("데이터_타이타닉제목"))
    st.caption(문구("데이터_타이타닉설명"))

    try:
        titanic = load_titanic_data()

        total_passengers = len(titanic)
        survived = int(titanic["Survived"].sum())
        survival_rate = (
            titanic["Survived"].mean() * 100
        )

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(문구("데이터_전체승객"), 문구("데이터_단위명", 값=f"{total_passengers:,}"))
        col2.metric(문구("데이터_생존자"), 문구("데이터_단위명", 값=f"{survived:,}"))
        col3.metric(
            문구("데이터_사망자"),
            문구("데이터_단위명", 값=f"{total_passengers - survived:,}")
        )
        col4.metric(
            문구("데이터_생존율"),
            f"{survival_rate:.1f}%"
        )

        # 차트 범례에 쓰는 생존 여부 이름과 집계 열 이름 (화면 표시용, 데이터셋 값은 그대로)
        생존_이름 = {0: 문구("데이터_사망"), 1: 문구("데이터_생존")}
        인원 = 문구("데이터_인원")

        tab1, tab2, tab3= st.tabs([
            문구("데이터_탭탐색"),
            문구("데이터_탭모델비교"),
            문구("데이터_탭생존예측")
        ])

        # ----------------------------------
        # TITANIC EDA
        # ----------------------------------

        with tab1:

            st.subheader(문구("데이터_EDA"))

            left, right = st.columns(2)

            with left:
                survival_counts = (
                    titanic["Survived"]
                    .value_counts()
                    .rename(index=생존_이름)
                    .reset_index()
                )

                survival_counts.columns = [
                    문구("데이터_생존여부"), 인원
                ]

                fig = px.pie(
                    survival_counts,
                    names=문구("데이터_생존여부"),
                    values=인원,
                    hole=0.55,
                    title=문구("데이터_차트생존분포")
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

                with st.expander(문구("데이터_차트해석")):
                    st.info(문구("데이터_해석생존분포"))

            with right:
                gender_survival = (
                    titanic.groupby(
                        ["Sex", "Survived"]
                    )
                    .size()
                    .reset_index(name=인원)
                )

                gender_survival["Survived"] = (
                    gender_survival["Survived"]
                    .map(생존_이름)
                )

                fig = px.bar(
                    gender_survival,
                    x="Sex",
                    y=인원,
                    color="Survived",
                    barmode="group",
                    title=문구("데이터_차트성별"),
                    labels={
                        "Sex": 문구("데이터_성별"),
                        인원: 문구("데이터_승객수")
                    }
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

                with st.expander(문구("데이터_차트해석")):
                    st.info(문구("데이터_해석성별"))

            left, right = st.columns(2)

            with left:
                class_survival = (
                    titanic.groupby(
                        ["Pclass", "Survived"]
                    )
                    .size()
                    .reset_index(name=인원)
                )

                class_survival["Survived"] = (
                    class_survival["Survived"]
                    .map(생존_이름)
                )

                fig = px.bar(
                    class_survival,
                    x="Pclass",
                    y=인원,
                    color="Survived",
                    barmode="group",
                    title=문구("데이터_차트등급"),
                    labels={
                        "Pclass": 문구("데이터_객실등급"),
                        인원: 문구("데이터_승객수")
                    }
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

                with st.expander(문구("데이터_차트해석")):
                    st.info(문구("데이터_해석등급"))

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
                ).size().reset_index(name=인원)

                age_survival["Survived"] = age_survival["Survived"].map(생존_이름)

                fig = px.line(
                    age_survival,
                    x="Age Group",
                    y=인원,
                    color="Survived",
                    markers=True,
                    title=문구("데이터_차트연령"),
                    labels={
                        "Age Group": 문구("데이터_연령대"),
                        인원: 문구("데이터_승객수"),
                        "Survived": 문구("데이터_생존여부")
                    },
                    color_discrete_map={
                        생존_이름[0]: "#0066CC",
                        생존_이름[1]: "#80C4FF"
                    }
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

                with st.expander(문구("데이터_차트해석")):
                    st.info(문구("데이터_해석연령"))

            st.subheader(문구("데이터_승객데이터"))

            # "male", "female"은 데이터셋 값이라 그대로 보여 주고, "전체"만 번역한다.
            gender_filter = st.selectbox(
                문구("데이터_성별필터"),
                ["데이터_전체", "male", "female"],
                format_func=lambda 값: 문구(값) if 값 == "데이터_전체" else 값
            )

            filtered_data = titanic.copy()

            if gender_filter != "데이터_전체":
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

            st.subheader(문구("데이터_모델성능비교"))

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
                    문구("데이터_최고모델", 모델=results['best_model'])
                )

                st.subheader(문구("데이터_최고모델지표"))

                evaluation = results["evaluation"]

                metric_cols = st.columns(3)

                metrics = [
                    ("Accuracy", 문구("데이터_정확도")),
                    ("Precision", 문구("데이터_정밀도")),
                    ("Recall", 문구("데이터_재현율")),
                    ("F1-score", 문구("데이터_F1점수")),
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

                    st.subheader(문구("데이터_혼동행렬"))

                    cm = pd.DataFrame(
                        results["confusion_matrix"],
                        index=[문구("데이터_실제사망"), 문구("데이터_실제생존")],
                        columns=[문구("데이터_예측사망"), 문구("데이터_예측생존")]
                    )

                    st.dataframe(cm)

            else:
                st.info(
                    문구("데이터_모델결과안내")
                )

        # ----------------------------------
        # SURVIVAL PREDICTION
        # ----------------------------------

        with tab3:

            st.subheader(문구("데이터_생존예측제목"))

            st.write(문구("데이터_생존예측설명"))

            with st.form("titanic_prediction_form"):

                col1, col2, col3 = st.columns(3)

                with col1:
                    pclass = st.selectbox(
                        문구("데이터_객실등급"),
                        [1, 2, 3]
                    )

                with col2:
                    age = st.number_input(
                        문구("데이터_나이"),
                        min_value=0,
                        max_value=100,
                        value=18,
                        step=1,
                        format="%d"
                    )

                with col3:
                    sex = st.selectbox(
                        문구("데이터_성별"),
                        ["male", "female"]
                    )

                submitted = st.form_submit_button(
                    문구("데이터_예측버튼")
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

                    st.markdown(f"##### {문구('데이터_예측결과')}")

                    result_title = 문구("데이터_생존") if prediction["survived"] else 문구("데이터_결과사망")
                    result_message = (
                        문구("데이터_결과생존메시지")
                        if prediction["survived"]
                        else 문구("데이터_결과사망메시지")
                    )

                    col1, col2 = st.columns(2, gap="medium")

                    with col1:
                        if prediction["survived"]:
                            st.success(f"**{result_title}**\n\n{result_message}")
                        else:
                            st.error(f"**{result_title}**\n\n{result_message}")

                    with col2:
                        st.metric(문구("데이터_예측신뢰도"), f"{probability:.2f}%")
                        st.progress(min(max(float(probability), 0), 100) / 100)

                    st.caption(
                        문구("데이터_예측근거")
                    )


                except requests.exceptions.RequestException as e:
                    st.error(문구("데이터_예측오류", 오류=e))

        # ----------------------------------
        # TEST DATASET PREDICTIONS
        # ----------------------------------

            st.subheader(문구("데이터_테스트예측"))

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
                    문구("데이터_CSV다운로드"),
                    data=test_df.to_csv(
                        index=False
                    ).encode("utf-8-sig"),
                    file_name="titanic_predictions.csv",
                    mime="text/csv"
                )

    except FileNotFoundError:
        st.error(문구("데이터_파일없음"))


# ==========================================
# 7. MOVIELENS ANALYSIS
# ==========================================

else:

    st.markdown(
        '<div class="section-label">DATASET 02</div>',
        unsafe_allow_html=True
    )

    st.header(문구("데이터_무비렌즈제목"))

    st.caption(문구("데이터_무비렌즈설명"))

    if "movielens_eda" not in st.session_state:
        st.session_state["movielens_eda"] = get_api_data("/movielens/eda")

    eda = st.session_state.get("movielens_eda")

    if eda:

        col1, col2, col3, col4 = st.columns(4)
        col1.metric(문구("데이터_전체영화"), 문구("데이터_단위편", 값=f"{eda['total_movies']:,}"))
        col2.metric(문구("데이터_전체평점"), 문구("데이터_단위개", 값=f"{eda['total_ratings']:,}"))
        col3.metric(문구("데이터_전체사용자"), 문구("데이터_단위명", 값=f"{eda['total_users']:,}"))
        col4.metric(문구("데이터_평균평점"), f"{eda['average_rating']:.2f}")

    else:
        st.info(
            문구("데이터_무비렌즈안내")
        )

    tab1, tab2 = st.tabs([
        문구("데이터_탭탐색"),
        문구("데이터_탭평점모델")
    ])

    # ----------------------------------
    # MOVIELENS EDA
    # ----------------------------------

    with tab1:

        st.subheader(문구("데이터_무비렌즈분석제목"))
            
        left, right = st.columns(2)

        with left:

            rating_df = pd.DataFrame(
                eda["rating_distribution"]
            )

            fig = px.bar(
                rating_df,
                x="Rating",
                y="Count",
                title=문구("데이터_차트평점분포"),
                labels={
                    "Rating": 문구("데이터_평점"),
                    "Count": 문구("데이터_평가수")
                }
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            with st.expander(문구("데이터_차트해석")):
                st.info(문구("데이터_해석평점"))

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
                title=문구("데이터_차트장르"),
                labels={
                    "Genres": 문구("데이터_장르"),
                    "Count": 문구("데이터_영화수")
                }
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            with st.expander(문구("데이터_차트해석")):
                st.info(문구("데이터_해석장르"))

        st.subheader(문구("데이터_TOP10"))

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

        st.subheader(문구("데이터_평점모델제목"))

        st.caption(문구("데이터_평점모델설명"))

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

            with st.expander(문구("데이터_지표해석보기")):
                st.info(문구("데이터_지표해석"))

            st.markdown(f"###### {문구('데이터_모델평가결과')}")

            st.write(문구("데이터_모델평가요약"))

            st.write("")

            st.subheader(문구("데이터_실제예측비교"))

            if model["r2"] >= 0.7:
                st.success(
                    문구("데이터_성능우수")
                )

            elif model["r2"] >= 0.4:
                st.warning(문구("데이터_성능보통"))

            col1, col2 = st.columns(2)

            col1.metric(
                문구("데이터_학습데이터"),
                f"{model['training_samples']:,}"
            )

            col2.metric(
                문구("데이터_테스트데이터"),
                f"{model['testing_samples']:,}"
            )

            comparison = pd.DataFrame(
                model["predictions"]
            )

            fig = px.scatter(
                comparison,
                x="Actual Rating",
                y="Predicted Rating",
                title=문구("데이터_차트실제예측"),
                labels={
                    "Actual Rating": 문구("데이터_실제평점"),
                    "Predicted Rating": 문구("데이터_예측평점")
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
                    title=문구("데이터_실제평점"),
                    range=[0.5, 5.5],
                    tickvals=[1, 2, 3, 4, 5],
                    gridcolor="#E5EAE8",
                    zeroline=False
                ),
                yaxis=dict(
                    title=문구("데이터_예측평점"),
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

            st.caption(문구("데이터_점선설명"))
            st.write("")

            st.subheader(문구("데이터_예측결과비교"))

            st.dataframe(
                comparison,
                use_container_width=True,
                hide_index=True
            )

        else:
            st.info(
                문구("데이터_모델실행안내")
            )


# ==========================================
# 8. FOOTER
# ==========================================

공통_푸터_표시()

공통_시작(언어_선택=False)