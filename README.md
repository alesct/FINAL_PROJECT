<div align="center">

# 분석 노트 · Analysis Notes

### 다섯 가지 AI 기술, 하나의 앱, 하나의 컨테이너

**생성형 질의응답 · 문서 기반 RAG · 이미지 분류 · 객체 탐지 · 데이터 분석 및 머신러닝**<br/>
FastAPI + Streamlit 구조로 서비스하고, n8n으로 자동화했으며, Docker로 패키징하여 Streamlit Community Cloud에 배포했습니다.

<br/>

![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Frontend-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Containerized-2496ED?style=for-the-badge&logo=docker&logoColor=white)
<br/>
![PyTorch](https://img.shields.io/badge/PyTorch-ResNet--18-EE4C2C?style=for-the-badge&logo=pytorch&logoColor=white)
![YOLO](https://img.shields.io/badge/Ultralytics-YOLOv8-111F68?style=for-the-badge)
![Gemini](https://img.shields.io/badge/Google%20Gemini-RAG-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![n8n](https://img.shields.io/badge/n8n-Automation-EA4B71?style=for-the-badge&logo=n8n&logoColor=white)

<br/>

<!-- TODO(Nicole): 앱 배포 후 "준비 중"을 실제 링크로 교체할 것. 예:
[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://YOUR-APP.streamlit.app) -->
**라이브 데모:** https://ai-analysis-notebook.streamlit.app/

[아키텍처](#architecture) · [주요 기능](#features) · [시작하기](#getting-started) · [API](#usage) · [팀 구성](#team) · [협업 방식](#how-we-worked)

</div>

---

## 한눈에 보기

| **5개** AI 모듈 | **2개** 서비스 | **2가지** 실행 방식 | **3명** 개발자 | **4주** 개발 기간 |
|:---:|:---:|:---:|:---:|:---:|
| Gemini · Data/ML · CNN · YOLO · RAG | FastAPI 백엔드 + Streamlit 프론트엔드 | Docker 컨테이너 또는 Streamlit Cloud | AI 분야별 담당자 1명 | 계획, 브랜치 작업, 코드 리뷰, 배포 |

---

## 목차

| | |
|---|---|
| [개요](#overview) | [사용 방법 및 API](#usage) |
| [시스템 아키텍처](#architecture) | [팀 구성 및 모듈 담당](#team) |
| [주요 기능](#features) | [협업 방식](#how-we-worked) |
| [기술 스택](#tech-stack) | [향후 계획](#roadmap) |
| [프로젝트 구조](#structure) | [라이선스](#license) |
| [시작하기](#getting-started) | |

---

<a id="overview"></a>

## 개요

대부분의 AI 데모는 하나의 모델만 단독으로 보여줍니다. **분석 노트(Analysis Notes)** 는 **서로 다른 다섯 가지 AI 기술을 하나의 일관된 웹 앱으로 통합**하고, 각 기술이 어떻게 구현되고, API로 제공되며, 사용자에게 표현되는지를 보여줍니다.

| # | 모듈 | 기술 | 사용자가 할 수 있는 일 |
|:---:|---|---|---|
| 1 | **Gemini** | 생성형 AI | 자유롭게 질문하고 Google Gemini의 답변을 받습니다 |
| 2 | **Data / ML** | 데이터 분석 및 머신러닝 | MovieLens와 Titanic 데이터셋을 탐색하고 머신러닝 결과를 확인합니다 |
| 3 | **CNN** | 이미지 분류 | 사진을 업로드하면 개인지 고양이인지를 신뢰도 점수와 어텐션 맵과 함께 확인합니다 |
| 4 | **YOLO** | 객체 탐지 | 이미지를 업로드하면 탐지된 객체를 바운딩 박스로 확인합니다 |
| 5 | **RAG** | 검색 증강 생성 | 앱에 대해 질문하면 앱의 자체 문서에 근거한 답변을 출처와 함께 받습니다 |

<!--
  TODO(Salsa): 2번 모듈 행을 확인하고 Data 페이지에서 보여주는 내용(차트, 모델, 평가 지표)을 정확히 기술할 것.
  TODO(Ale): 3번, 4번 모듈 행을 확인할 것(분류 클래스, YOLO 세부 사항).
-->

**본 프로젝트의 특징**

- **다섯 개의 데모가 아닌 하나의 제품.** 공통 디자인 시스템, 홈 페이지, 언어 전환 기능, 주간/야간 모드를 통해 다섯 가지 기술을 하나의 앱처럼 사용할 수 있습니다.
- **명확한 관심사 분리.** 모든 모델 로직은 FastAPI 백엔드에서 처리하고, 프론트엔드는 HTTP로만 통신합니다. 전체 흐름은 MVC 구조를 따릅니다: Streamlit(View) → FastAPI(Controller) → Services(Model).
- **신뢰할 수 있는 AI.** RAG 모듈은 검색된 출처만을 근거로 답변하고, 출처를 인용하며, 문서에 답이 없을 경우 그 사실을 명시적으로 안내합니다.
- **질문에 대한 자동 응답.** FAQ 양식으로 접수된 방문자 질문은 n8n 워크플로우로 전달되어 Gemini가 답변 초안을 작성하고 이메일로 발송합니다. AI가 답변하지 못하는 경우에는 팀에게 전달됩니다.
- **어디서나 실행 가능.** 전체 스택이 하나의 Docker 이미지로 빌드되며, 모듈 코드를 수정하지 않고도 동일한 코드를 Streamlit Community Cloud에 배포할 수 있습니다.

---

<a id="architecture"></a>

## 시스템 아키텍처

본 앱은 사용자가 보는 **Streamlit 프론트엔드**와 모든 모델 로직이 실행되는 **FastAPI 백엔드**로 나뉩니다. 프론트엔드는 모델 코드를 직접 가져오지 않습니다. 각 페이지는 백엔드에 HTTP 요청을 보내고, 백엔드는 이를 해당 서비스로 전달합니다.

```mermaid
flowchart LR
    U["사용자 (브라우저)"] -->|"HTTPS"| FE

    subgraph APP["분석 노트 실행 환경"]
        direction LR
        subgraph FE["Streamlit 프론트엔드 (View)"]
            HOME["홈<br/>모듈 카드 · 테마<br/>언어 · 주간/야간 · FAQ"]
            P1["1 · Gemini"]
            P2["2 · Data / ML"]
            P3["3 · CNN"]
            P4["4 · YOLO"]
            P5["5 · RAG"]
        end

        subgraph BE["FastAPI 백엔드 (Controller), 127.0.0.1:8000, 내부 전용"]
            R1["/gemini"]
            R2["Data / ML 라우트"]
            R3["/cnn/predict"]
            R4["YOLO 라우트"]
            RF["/faq/question"]
            GS["gemini_service<br/>지연 초기화 클라이언트"]
            RS["rag_service<br/>청크 분할 · 임베딩 · 코사인 상위 3개"]
            DS["Data / ML 서비스<br/>pandas · scikit-learn"]
            CS["CNN 서비스<br/>ResNet-18"]
            YS["YOLO 서비스<br/>YOLOv8n"]
        end

        DOCS[("data/rag_docs/*.md")]
        DATA[("MovieLens .dat<br/>Titanic .csv")]
    end

    GEM["Google Gemini API<br/>텍스트 생성 + 임베딩"]
    N8N["n8n 워크플로우<br/>FAQ 자동 답변"]
    MAIL["Gmail SMTP<br/>방문자 + 팀"]

    P1 & P5 --> R1
    P2 --> R2
    P3 --> R3
    P4 --> R4
    HOME --> RF

    R1 --> GS
    R1 --> RS
    RS --> GS
    RS --> DOCS
    GS -->|"GEMINI_API_KEY"| GEM
    R2 --> DS --> DATA
    R3 --> CS
    R4 --> YS
    RF -->|"웹훅"| N8N
    N8N -->|"답변 초안"| GEM
    N8N --> MAIL
```

### 요청 처리 흐름

1. **사용자가 페이지를 사용합니다.** 예를 들어 RAG 페이지에서 질문을 하거나 CNN 페이지에서 사진을 업로드합니다.
2. **페이지가 `BACKEND_URL`로 백엔드를 호출합니다.** 이때 타임아웃을 설정하고, 연결 문제가 발생하면 명확한 한국어 오류 메시지를 표시합니다.
3. **FastAPI 라우터가 입력값을 검증**한 뒤 해당 서비스로 전달합니다. 서비스는 불러온 모델과 임베딩을 모듈 단위 상태로 유지하므로, 무거운 작업은 한 번만 수행하고 재사용합니다.
4. **서비스가 모델을 실행합니다.** Gemini 호출, 임베딩 검색, CNN 순전파, YOLO 추론, 또는 pandas/scikit-learn 연산을 수행합니다.
5. **백엔드가 결과를 반환합니다.** 성공 시에는 일반 JSON 딕셔너리를, 실패 시에는 한국어 메시지가 담긴 `HTTPException`을 반환합니다.
6. **페이지가 결과를 화면에 표시합니다.** 답변, 차트, 진행 막대, 바운딩 박스, 3D 어텐션 맵 등의 형태로 보여줍니다.

### 하나의 코드베이스, 두 가지 실행 방식

FastAPI 백엔드는 외부에 공개되지 않으며, 항상 프론트엔드와 같은 환경의 `127.0.0.1:8000`에서 실행됩니다. 두 실행 환경의 차이는 **백엔드를 누가 시작하는가**에 있습니다.

```mermaid
flowchart TB
    CODE["동일한 저장소<br/>backend/ · frontend/ · data/"]

    CODE --> DOCKER
    CODE --> CLOUD

    subgraph DOCKER["Docker (로컬, Codespaces, 일반 서버)"]
        direction TB
        D1["start.sh"] --> D2["uvicorn backend.main:app<br/>127.0.0.1:8000 (백그라운드)"]
        D1 --> D3["streamlit run app.py<br/>0.0.0.0:7860"]
    end

    subgraph CLOUD[" Streamlit Community Cloud (라이브 데모)"]
        direction TB
        C1["frontend/streamlit_app.py<br/>(런처)"] --> C2["uvicorn을 서브프로세스로<br/>한 번 실행하고 준비될 때까지 대기"]
        C1 --> C3["app.py를 수정 없이 실행"]
    end

    classDef code fill:#0E3B43,stroke:#0E3B43,color:#ffffff
    class CODE code
```

- **Docker:** `start.sh`가 Uvicorn을 백그라운드에서 실행한 뒤, 팀 테마가 적용되도록 `frontend/` 폴더에서 Streamlit을 실행합니다.
- **Streamlit Community Cloud:** 이 플랫폼은 Streamlit만 실행하므로, 작은 런처(`frontend/streamlit_app.py`)가 서버 프로세스당 한 번 백엔드를 시작하고, 포트가 응답할 때까지 기다린 후 기존 홈 페이지를 실행합니다. **배포를 위해 모듈 코드를 수정하지 않았습니다.**

---

<a id="features"></a>

## 주요 기능

### 대화형 AI
- **Google Gemini를 활용한 자유 질의응답** 기능을 제공하며, 처음 사용하는 사람을 위한 예시 질문을 함께 제공합니다.
- **장애가 격리된 AI 계층.** Gemini 클라이언트는 첫 요청 시점에 생성(지연 초기화)되므로, API 키가 없거나 잘못되어도 Gemini와 RAG 페이지에만 영향을 줍니다. 비전 및 데이터 모듈은 정상적으로 동작합니다.
- **명확한 오류 규약:** 빈 질문은 `400`, 요청 한도 초과는 `429`, API 키 누락은 `500`, Gemini 서버 오류는 `502`로 응답하며, 각각 한국어 메시지를 함께 반환합니다.

### 문서 기반 답변 (RAG)
- **제목 단위 청크 분할.** `data/rag_docs/`의 각 도움말 문서를 `##` 제목 기준으로 나누어, 하나의 청크가 하나의 주제를 다루도록 했습니다.
- **비대칭 검색 임베딩.** `gemini-embedding-001`을 사용하여 문서 청크에는 `RETRIEVAL_DOCUMENT`, 질문에는 `RETRIEVAL_QUERY`를 적용합니다.
- **의존성을 최소화한 벡터 검색.** 별도의 벡터 데이터베이스 없이 NumPy 코사인 유사도로 상위 3개 청크를 찾습니다.
- **환각(hallucination) 방지 장치.** 모델은 제공된 출처만을 근거로 한국어로 답변하고, 출처를 `[n]` 형식으로 인용해야 합니다. 출처에 해당 내용이 없으면 "문서에서 해당 정보를 찾을 수 없습니다."라고만 답합니다.
- **투명한 근거 제시.** 출처를 유사도 막대와 함께 보여주며, "근거만 검색" 모드에서는 검색 결과만 확인할 수 있습니다.

```mermaid
sequenceDiagram
    autonumber
    actor U as 사용자
    participant P as Streamlit RAG 페이지
    participant API as FastAPI /gemini/rag
    participant R as rag_service
    participant G as Gemini API

    Note over R: 도움말 문서는 제목 단위로 분할되어<br/>미리 임베딩됨 (RETRIEVAL_DOCUMENT)
    U->>P: 질문 입력 후 "답변 받기" 클릭
    P->>API: POST /gemini/rag
    API->>R: 질문 전달
    R->>G: 질문 임베딩 (RETRIEVAL_QUERY)
    G-->>R: 질문 벡터
    R->>R: 모든 청크와 코사인 유사도 계산, 상위 3개 선택
    R->>G: 질문 + 번호가 붙은 출처 3개 + "출처만 근거로 답변"
    G-->>R: [1] [2] [3] 인용이 포함된 한국어 답변
    R-->>API: 답변 + 출처 + 유사도 점수
    API-->>P: JSON 응답
    P-->>U: 답변, 인용 출처, 유사도 막대
```

### 컴퓨터 비전
<!-- TODO(Ale): 세부 기능(YOLO 클래스, 임계값, 시각화 방식)을 추가할 것. -->
- 사전 학습된 **ResNet-18**을 이용한 **개/고양이 분류**. 모델이 확신하지 못하는 경우에는 추측하는 대신 **"불확실"** 을 반환합니다.
- **설명 가능한 결과**를 세 개의 탭으로 구성된 결과 창에서 제공합니다.
  - 그룹별 점수
  - ImageNet 상위 5개 예측
  - 모델이 사진의 어느 부분을 근거로 판단했는지 보여주는 **3D 어텐션 맵**(Plotly surface)
- **Ultralytics YOLOv8n**을 이용한 **객체 탐지**. 업로드한 이미지에 바운딩 박스와 라벨을 표시합니다.
- `data/sample_images/`의 **샘플 이미지**를 제공하여, 자신의 파일이 없어도 누구나 모델을 사용해 볼 수 있습니다.

### 데이터 분석 및 머신러닝
<!-- TODO(Salsa): 세부 기능(분석 내용, 모델, 평가 지표, 차트)을 추가할 것. -->
- `movies.dat`, `ratings.dat`, `users.dat`를 기반으로 한 **MovieLens 분석**.
- pandas와 scikit-learn을 이용한 `titanic.csv` / `test.csv` 기반 **Titanic 생존 예측 모델링**.

### FAQ 자동 답변 (n8n)

![n8n](n8n/images/wf.png)

방문자가 홈 페이지의 FAQ 양식을 제출하면, 질문은 데이터베이스에 저장되는 데 그치지 않습니다. **n8n 워크플로우**("분석 노트 · FAQ 자동 답변")가 곧바로 이메일로 답변을 보냅니다.

```mermaid
flowchart LR
    F["홈 페이지<br/>FAQ 양식"] -->|"POST /faq/question"| API["FastAPI"]
    API -->|"질문 전달"| W

    subgraph N8N["⚙️ n8n · 분석 노트 FAQ 자동 답변"]
        direction LR
        W["FAQ Question<br/>웹훅 (POST)"] --> BP["Build Prompt<br/>프롬프트 생성"]
        BP --> AG["Ask Gemini<br/>HTTP + Header Auth"]
        AG --> FE["Format Email<br/>이메일 형식화"]
        FE --> OK{"답변 정상 여부"}
    end

    OK -->|"true"| EV["방문자에게 발송<br/>BCC → COPY_TO"]
    OK -->|"false"| ET["팀에게 발송<br/>'직접 답변 필요'"]

    classDef ok fill:#e9f5db,stroke:#6a994e,color:#1b3a10
    classDef fail fill:#fde2e4,stroke:#d6687a,color:#3a0d12
    class EV ok
    class ET fail
```

| 노드 | 역할 |
|---|---|
| **FAQ Question** (웹훅) | FastAPI로부터 방문자의 이름, 이메일, 질문, 언어를 전달받습니다 |
| **Build Prompt** (Code) | 프로젝트 요약, 질문, 방문자의 언어를 바탕으로 Gemini 프롬프트를 생성하며, `TEAM_EMAIL`과 `COPY_TO` 설정을 보관합니다 |
| **Ask Gemini** (HTTP Request) | n8n의 **Header Auth** 자격 증명으로 인증하여 Gemini API를 호출하므로, 워크플로우에 API 키가 노출되지 않습니다 |
| **Format Email** (Code) | Gemini의 답변을 깔끔한 이메일 본문으로 변환합니다 |
| **Answer OK?** (IF) | Gemini가 사용 가능한 답변을 반환했는지 확인합니다 |
| **Email Visitor** (Send Email) | 방문자에게 답변을 보내고, 팀을 **숨은 참조(BCC)** (`COPY_TO`)에 포함하여 발송 내용을 모두가 확인할 수 있게 합니다 |
| **Email Team (fallback)** (Send Email) | Gemini가 실패하면 해당 질문에 **사람이 직접 답변해야 한다**는 알림을 팀 전체에 보내, 어떤 질문도 누락되지 않도록 합니다 |

두 이메일 노드는 모두 **Gmail SMTP**로 발송합니다. 프롬프트는 Gemini가 프로젝트 요약만을 근거로 방문자의 언어로 답하고, 내용을 지어내는 대신 팀에게 질문을 넘기도록 지시하여 AI의 답변이 근거를 벗어나지 않도록 합니다.

<!-- TODO(Nicole): 워크플로우를 내보내기(n8n → ⋯ → Download)하여 n8n/faq_auto_reply.json 등으로 커밋하고 여기에 링크할 것. -->

### 통합된 사용자 경험
- 다섯 개 모듈로 연결되는 **모듈 카드가 있는 홈 페이지**와, 앱의 작동 방식을 보여주는 MVC 흐름도를 제공합니다.
- 언어 전환 기능을 갖춘 **다국어 인터페이스**와, 직접 조정한 색상 팔레트를 적용한 **주간/야간 모드**를 제공합니다.
- 방문자의 질문을 백엔드로 보내는 **질문 양식이 포함된 FAQ 창**을 제공합니다.
- **한국어에 맞춘 렌더링.** `**텍스트**` 바로 뒤에 한국어 조사가 붙으면(예: `**FastAPI**는`) Markdown 굵은 글씨가 적용되지 않는 문제가 있어, AI 답변의 굵은 글씨를 HTML로 변환하여 표시합니다.

---

<a id="tech-stack"></a>

## 기술 스택

| 계층 | 기술 | 선택 이유 |
|---|---|---|
| **언어** | Python 3.11 | 머신러닝, 백엔드, 프론트엔드를 하나의 언어로 개발할 수 있습니다. PyTorch 및 Ultralytics 호환성을 위해 3.11을 팀 표준으로 정했습니다. |
| **백엔드** | FastAPI · Uvicorn · Pydantic | 빠르고 타입 기반의 요청 검증과 OpenAPI 문서 자동 생성을 지원하며, UI와 모델 사이의 경계를 명확히 합니다. |
| **프론트엔드** | Streamlit (멀티페이지) · Plotly | 순수 Python으로 대화형 머신러닝 페이지를 빠르게 만들 수 있으며, 모듈마다 하나의 페이지로 구성했습니다. |
| **생성형 AI** | Google Gemini (`google-genai`) | 한국어 출력 품질이 우수하고 응답이 빠르며, 학생 프로젝트에 적합한 무료 사용 구간을 제공합니다. |
| **임베딩** | `gemini-embedding-001` | 작업별 임베딩(`RETRIEVAL_DOCUMENT` / `RETRIEVAL_QUERY`)으로 검색 품질을 높일 수 있습니다. |
| **벡터 검색** | NumPy | 문서 규모가 작아, 벡터 DB를 운영하는 것보다 메모리 내 코사인 검색이 더 간단하고 빠릅니다. |
| **딥러닝** | PyTorch · torchvision (ResNet-18) | 검증된 사전 학습 모델을 사용할 수 있으며, CPU 전용 패키지로 배포 용량을 줄였습니다. |
| **객체 탐지** | Ultralytics YOLOv8 | 성능이 우수한 사전 학습 탐지기를 간단한 Python API로 사용할 수 있습니다. |
| **데이터 / ML** | pandas · scikit-learn | 정형 데이터 분석과 전통적인 머신러닝을 위한 표준 도구입니다. |
| **워크플로우 자동화** | n8n · Gmail SMTP | FAQ 이메일 처리를 시각적인 로우코드 워크플로우로 구성하여, 앱 코드를 수정하지 않고도 쉽게 확인, 변경, 확장할 수 있습니다. |
| **컨테이너화** | Docker (`python:3.11-slim-bookworm`) | 전체 스택을 재현 가능한 하나의 이미지로 구성합니다. |
| **호스팅** | Streamlit Community Cloud | Streamlit 앱 전용 무료 호스팅으로, GitHub에서 바로 배포할 수 있고 시크릿 관리 기능을 기본 제공합니다. |
| **개발 환경** | GitHub Codespaces | Docker를 사용할 수 있는 클라우드 리눅스 환경으로, 소프트웨어 설치가 제한된 학교 실습실 PC에서도 사용할 수 있습니다. |

<!-- TODO(Ale/Salsa): 위 표에 없는 각 모듈의 라이브러리를 추가할 것. -->

---

<a id="structure"></a>

## 프로젝트 구조

```text
FINAL_PROJECT/
├── backend/                  # FastAPI 앱 (Controller + Services)
│   ├── main.py               # 앱을 생성하고 각 모듈의 라우터를 등록
│   ├── schemas.py            # 공통 요청/응답 모델
│   ├── storage.py
│   ├── routers/              # 모듈별 라우터 (예: gemini.py)
│   └── services/             # 모델 로직 (예: gemini_service.py, rag_service.py)
├── frontend/                 # Streamlit 앱 (View)
│   ├── app.py                # 홈 페이지: 모듈 카드, MVC 흐름도, FAQ, 팀 소개
│   ├── streamlit_app.py      # Streamlit Cloud 런처 (백엔드 시작 후 app.py 실행)
│   ├── common.py             # 공통 테마, 언어 전환, 주간/야간 모드
│   ├── pages/                # 1_Gemini · 2_Data_ML · 3_CNN · 4_YOLO · 5_RAG
│   ├── assets/               # style.css, theme.css, 로고
│   └── .streamlit/config.toml
├── data/
│   ├── rag_docs/             # RAG 모듈에서 사용하는 한국어 도움말 문서
│   ├── sample_images/        # 비전 모듈 체험용 이미지
│   ├── movies.dat · ratings.dat · users.dat   # MovieLens
│   └── titanic.csv · test.csv                 # Titanic
├── Dockerfile                # 단일 컨테이너 빌드 (백엔드 + 프론트엔드)
├── start.sh                  # 컨테이너 실행 스크립트
├── requirements.txt          # Python 의존성 (CPU 전용 PyTorch)
├── packages.txt              # Streamlit Cloud용 시스템 라이브러리 (OpenCV/YOLO)
├── .streamlit/config.toml    # Streamlit Cloud용 테마 사본
├── yolov8n.pt                # YOLO 모델 가중치
└── .env.example              # 환경 변수 템플릿 (실제 키 미포함)
```

---

<a id="getting-started"></a>

## 시작하기

### 사전 준비

- **Python 3.11**
- **Git**
- **Docker** (선택 사항, 컨테이너로 실행할 경우에만 필요)
- [Google AI Studio](https://aistudio.google.com/)에서 발급받은 **Google Gemini API 키** (Gemini와 RAG 페이지에만 필요)

### 방법 A: 로컬에서 실행

**1. 저장소 복제**

```bash
git clone https://github.com/alesct/FINAL_PROJECT.git
cd FINAL_PROJECT
```

**2. 가상 환경 생성 및 활성화**

<table>
<tr><th>macOS / Linux</th><th>Windows (명령 프롬프트)</th></tr>
<tr><td>

```bash
python3.11 -m venv .venv
source .venv/bin/activate
```

</td><td>

```bat
py -3.11 -m venv .venv
.venv\Scripts\activate
```

</td></tr>
</table>

**3. 의존성 설치**

```bash
pip install -r requirements.txt
```

**4. 환경 변수 설정**

`.env.example`을 `.env`로 복사한 뒤(macOS/Linux는 `cp`, Windows는 `copy`), `your-gemini-api-key-here`를 실제 키로 바꿉니다. `.env`는 Git 추적 대상에서 제외되어 있어 커밋되지 않습니다.

**5. 백엔드 실행 (터미널 1, 저장소 루트에서)**

```bash
uvicorn backend.main:app --reload --port 8000
```

대화형 API 문서: http://localhost:8000/docs

**6. 프론트엔드 실행 (터미널 2)**

```bash
cd frontend
streamlit run app.py
```

http://localhost:8501 에 접속합니다.

### 방법 B: Docker로 실행

```bash
docker build -t final-project .
docker run --rm -p 7860:7860 -e GEMINI_API_KEY final-project
```

로그에 `Application startup complete.`와 `You can now view your Streamlit app`이 모두 표시되면 http://localhost:7860 에 접속합니다.

값 없이 `-e GEMINI_API_KEY`만 지정하면 현재 셸의 환경 변수에서 키를 컨테이너로 전달하므로, 키가 파일에 기록되거나 이미지에 포함되지 않습니다. GitHub Codespaces에서는 Codespaces 시크릿으로 저장합니다.

### 방법 C: Streamlit Community Cloud에 배포

1. [share.streamlit.io](https://share.streamlit.io)에서 **Create app**을 선택하고, 실행 파일로 `frontend/streamlit_app.py`(`app.py`가 아닌 런처)를 지정합니다.
2. **Advanced settings**에서 **Python 3.11**을 선택하고 다음 시크릿을 추가합니다.
   ```toml
   GEMINI_API_KEY = "your-gemini-api-key"
   BACKEND_URL = "http://127.0.0.1:8000"
   ```
3. **Deploy**를 클릭합니다. Streamlit Cloud가 `requirements.txt`(CPU 전용 PyTorch)와 `packages.txt`(시스템 라이브러리)를 설치하고, 런처가 백엔드를 자동으로 시작합니다.

### 환경 변수

| 변수 | 설명 | 필수 여부 | 예시 값 |
|---|---|---|---|
| `GEMINI_API_KEY` | Gemini 및 RAG 모듈용 Google AI Studio API 키 | 필수 (1번, 5번 모듈) | `your-gemini-api-key-here` |
| `GEMINI_MODEL` | 텍스트 생성에 사용하는 Gemini 모델 | 선택 | `gemini-3.6-flash` |
| `GEMINI_EMBED_MODEL` | RAG 청크와 질문 임베딩에 사용하는 모델 | 선택 | `gemini-embedding-001` |
| `BACKEND_URL` | 프론트엔드가 API에 접속하는 주소 | 선택 | `http://localhost:8000` (로컬), `http://127.0.0.1:8000` (Docker, Cloud) |
| `PORT` | 컨테이너 내부에서 Streamlit이 사용하는 포트 | 선택 | `7860` |
| `N8N_WEBHOOK_URL` | n8n "FAQ Question" 웹훅의 운영 URL로, FAQ 질문이 이 주소로 전달됩니다 | 선택 (미설정 시 FAQ 이메일 기능 비활성화) | `https://your-n8n-host/webhook/...` |

<!-- TODO(Ale/Salsa): 각 모듈에서 사용하는 환경 변수를 추가할 것.
     TODO(Nicole): 백엔드에서 실제로 사용하는 n8n 웹훅 URL 변수명을 확인할 것. -->

**n8n 설정** (본 저장소가 아닌 n8n 내부에서 설정): **Build Prompt** 노드의 `TEAM_EMAIL`과 `COPY_TO`, **Ask Gemini** 노드에서 사용하는 Gemini 키를 담은 **Header Auth** 자격 증명, 두 이메일 노드의 **Gmail SMTP** 자격 증명.

---

<a id="usage"></a>

## 🔌 사용 방법 및 API

백엔드가 실행 중이면 **`/docs`**(Swagger UI)와 **`/redoc`** 에서 전체 대화형 API 문서를 확인할 수 있습니다.

### Gemini 및 RAG

| 메서드 | 엔드포인트 | 설명 |
|---|---|---|
| `POST` | `/gemini/ask` | Gemini에게 자유롭게 질문합니다 |
| `POST` | `/gemini/rag/search` | 질문과 가장 관련 있는 문서 청크 3개를 유사도 점수와 함께 반환합니다 (답변 생성 없음) |
| `POST` | `/gemini/rag` | 검색된 청크를 근거로 `[n]` 인용이 포함된 답변과 사용한 출처를 반환합니다 |

<!-- TODO(Nicole): 질문_요청(backend/schemas.py)의 실제 요청 필드명을 확인하고 아래 예시를 수정할 것. -->

```bash
# Gemini에게 질문
curl -X POST http://localhost:8000/gemini/ask \
  -H "Content-Type: application/json" \
  -d '{"질문": "FastAPI와 Streamlit의 차이를 한 문단으로 설명해 줘."}'

# 문서 기반 답변 (RAG)
curl -X POST http://localhost:8000/gemini/rag \
  -H "Content-Type: application/json" \
  -d '{"질문": "CNN이 불확실이라고 나오는 건 언제야?"}'
```

| 상태 코드 | 의미 |
|---|---|
| `400` | 질문이 비어 있음 |
| `429` | Gemini 요청 한도 초과, 잠시 후 다시 시도 |
| `500` | 서버에 `GEMINI_API_KEY`가 설정되지 않음 |
| `502` | Gemini에서 오류 반환 |

### 비전

| 메서드 | 엔드포인트 | 설명 |
|---|---|---|
| `POST` | `/cnn/predict` | 이미지를 업로드하면(`multipart/form-data`, 필드명 `file`) 라벨, 신뢰도, 그룹별 점수, 상위 5개 예측, 어텐션 맵을 반환합니다 |

```bash
curl -X POST http://localhost:8000/cnn/predict -F "file=@data/sample_images/your-image.jpg"
```

<!--
  TODO(Ale): 비전 표에 YOLO 엔드포인트를 추가할 것.
  TODO(Salsa): Data / ML 엔드포인트 표를 추가할 것.
-->

### RAG 모듈에 지식 추가하기

1. `data/rag_docs/`에 Markdown 파일을 추가하거나 수정합니다.
2. 각 제목이 하나의 검색 단위 청크가 되므로, 주제마다 별도의 `## ` 제목 아래에 작성합니다.
3. 문서가 다시 임베딩되도록 백엔드를 재시작합니다.

---

<a id="team"></a>

## 팀 구성 및 모듈 담당

<table>
<tr>
<td align="center" width="33%">
<a href="https://github.com/alesct"><img src="https://github.com/alesct.png?size=120" width="90" alt="Ale"/><br/><b>Ale</b></a><br/>
<sub>🅱 비전 및 제품 디자인</sub><br/>
<sub>CNN · YOLO · 테마 · 홈 페이지</sub>
</td>
<td align="center" width="33%">
<a href="https://github.com/salsabilaslh"><img src="https://github.com/salsabilaslh.png?size=120" width="90" alt="Salsa"/><br/><b>Salsa</b></a><br/>
<sub>🅰 데이터 분석 및 머신러닝</sub><br/>
<sub>MovieLens · Titanic</sub>
</td>
<td align="center" width="33%">
<a href="https://github.com/canlasnicole"><img src="https://github.com/canlasnicole.png?size=120" width="90" alt="Nicole"/><br/><b>Nicole</b></a><br/>
<sub>🅲 언어 AI 및 인프라</sub><br/>
<sub>Gemini · RAG · n8n · Docker · 배포 · README</sub>
</td>
</tr>
</table>

### Nicole: 언어 AI 및 인프라

- **프레임워크 없이 근거 기반 RAG 시스템을 구축했습니다.** LangChain이나 벡터 DB 없이 제목 단위 청크 분할, 비대칭 검색 임베딩, NumPy 코사인 검색, 그리고 출처 인용을 강제하고 답이 없을 때 "찾을 수 없음"을 명시하는 프롬프트로 환각을 억제했습니다.
- **AI 계층에 장애 격리를 설계했습니다.** 클라이언트를 지연 초기화하여 API 키가 없어도 비전 및 데이터 모듈이 중단되지 않도록 했으며, 외부 오류는 `400/429/500/502` 규약으로 명확하게 구분했습니다.
- **한국어 특유의 렌더링 오류를 해결했습니다.** `**텍스트**` 뒤에 한국어 조사가 붙으면 Markdown 굵은 글씨 규칙이 적용되지 않으므로, 화면에 표시하기 전에 AI 답변을 HTML 굵은 글씨로 변환했습니다.
- **두 개의 프로세스와 여러 모델로 구성된 앱을 하나의 이미지로 컨테이너화했습니다.**
  - 이미지 용량을 줄이기 위해 CPU 전용 PyTorch 사용
  - 빌드 시점에 ResNet-18 가중치를 포함하여 첫 실행 시 다운로드 지연 제거
  - 쓰기 가능한 캐시 경로를 갖춘 비루트(non-root) 실행 환경
  - 프록시 환경에 맞춘 Streamlit 설정
- **모듈 코드를 수정하지 않고 배포했습니다.** FastAPI를 서버당 정확히 한 번 서브프로세스로 실행하고, 포트를 확인하여 준비가 끝날 때까지 기다린 뒤 기존 홈 페이지를 그대로 실행하는 Streamlit Cloud 런처를 작성했습니다. Docker 환경과 동일하게 동작하도록 `packages.txt`와 루트 테마 설정도 추가했습니다.
- **n8n으로 FAQ 응답을 자동화했습니다.** 웹훅 → Gemini → 이메일로 이어지는 워크플로우를 구축하여 방문자의 질문에 해당 언어로 답변하고, 모든 답변에 팀을 숨은 참조로 포함하며, AI가 실패하면 "직접 답변 필요" 알림을 보내도록 했습니다. 자격 증명은 워크플로우가 아닌 n8n의 자격 증명 저장소에 보관합니다.
- **저장소 관리 및 시크릿 처리 체계를 마련했습니다.**
  - 저장소의 첫 `.gitignore` 작성
  - 실제 import 기준으로 의존성 재구성
  - 플레이스홀더만 담은 `.env.example`
  - 셸 스크립트의 LF 줄바꿈 강제
  - 키는 플랫폼 시크릿으로만 주입

### Ale: 컴퓨터 비전 및 제품 디자인

<!-- TODO(Ale): 기술적 과제와 의사 결정에 대해 3~5개 항목으로 수정 또는 보완할 것. -->
- 사전 학습된 ResNet-18 기반의 **CNN 분류기를 구축**했습니다. 신뢰도가 낮은 사진에는 **불확실 결과**를 반환하고, 그룹별 점수, ImageNet 상위 5개 예측, 3D 어텐션 맵으로 **설명 가능한 결과**를 제공합니다.
- Ultralytics를 이용한 **YOLOv8 객체 탐지를 구현**했습니다.
- **제품 경험을 설계했습니다.**
  - 공통 테마
  - 모듈 카드와 MVC 흐름도가 있는 홈 페이지
  - 주간/야간 팔레트를 갖춘 다국어 인터페이스
  - 백엔드와 연결된 질문 양식이 포함된 FAQ 창

### Salsa: 데이터 분석 및 머신러닝

<!-- TODO(Salsa): 기술적 과제와 의사 결정에 대해 3~5개 항목으로 수정 또는 보완할 것. -->
- pandas와 scikit-learn을 활용하여 MovieLens 및 Titanic 데이터셋 기반의 **데이터 분석 및 머신러닝 모듈을 구축**했습니다.

---

<a id="how-we-worked"></a>

## 협업 방식

저희는 소규모 개발팀처럼 프로젝트를 운영했습니다. 담당 영역을 명확히 나누고, 일정을 고정하고, 공통 Git 워크플로우를 따랐으며, 진행 상황은 체크리스트와 작업 보드가 있는 공유 Notion 페이지 하나로 관리했습니다.

### 업무 분담

업무는 계층(프론트엔드/백엔드)이 아닌 **AI 분야 기준**으로 나누었습니다. 이를 통해 각자가 자신의 모듈을 **처음부터 끝까지**(서비스, API 라우트, Streamlit 페이지) 담당하고, 독립적으로 개발, 테스트, 시연할 수 있었습니다.

```mermaid
flowchart TB
    T["텀 프로젝트<br/>AI 모듈 5개 · 앱 1개"]

    T --> A["🅰 데이터<br/><b>Salsa</b>"]
    T --> B["🅱 비전<br/><b>Ale</b>"]
    T --> C["🅲 언어<br/><b>Nicole</b>"]

    A --> A1["2번 모듈<br/>MovieLens + Titanic<br/>EDA 및 ML"]

    B --> B1["3번 모듈<br/>CNN"]
    B --> B2["4번 모듈<br/>YOLO"]
    B --> B3["테마 +<br/>홈 페이지"]

    C --> C1["1번 모듈<br/>Gemini"]
    C --> C2["5번 모듈<br/>RAG"]
    C --> C3["Docker · 배포<br/>· n8n · README"]

    classDef root fill:#0E3B43,stroke:#0E3B43,color:#ffffff
    classDef salsa fill:#fde2e4,stroke:#d6687a,color:#3a0d12
    classDef ale fill:#dbeafe,stroke:#3b82f6,color:#0b2545
    classDef nicole fill:#e9f5db,stroke:#6a994e,color:#1b3a10
    class T root
    class A,A1 salsa
    class B,B1,B2,B3 ale
    class C,C1,C2,C3 nicole
```

| 역할 | 담당자 | 담당 범위 | 분담 이유 |
|---|---|---|---|
| **A · 데이터** | Salsa | 2번 모듈: MovieLens + Titanic EDA 및 ML | 노트북 작업, pandas, 모델링이 포함된 가장 작업량이 많은 모듈이므로 전담자를 배정했습니다 |
| **B · 비전** | Ale | 3번, 4번 모듈: CNN + YOLO, 테마 및 홈 페이지 | CNN과 YOLO는 업로드 → 추론 → 시각화라는 동일한 흐름을 공유하므로, 남는 시간을 제품 디자인에 활용할 수 있었습니다 |
| **C · 언어** | Nicole | 1번, 5번 모듈: Gemini + RAG, Docker, 배포, README | 두 모듈 모두 Gemini API를 사용하고 범위가 비교적 가벼워, 인프라와 문서화까지 맡을 수 있었습니다 |

### 일정

발표일을 기준으로 거꾸로 계획하여, 통합과 배포를 마지막에 몰아서 하지 않고 별도의 한 주를 배정했습니다.

```mermaid
gantt
    title 프로젝트 일정 (2026)
    dateFormat YYYY-MM-DD
    axisFormat %m/%d

    section 1주차
    환경 설정 + 공통 골격             :done,   w1a, 2026-11-11, 2026-11-14
    모듈별 초기 버전                  :done,   w1b, 2026-11-13, 2026-11-18

    section 2주차
    모듈 완성 + main 병합             :active, w2a, 2026-11-18, 2026-11-25
    Docker 조기 구축                  :active, w2b, 2026-11-19, 2026-11-25

    section 3주차
    통합 + 전체 테스트                :        w3a, 2026-11-25, 2026-11-29
    배포 + README                     :        w3b, 2026-11-26, 2026-11-30
    앱 최종 완성                      :crit, milestone, m1, 2026-11-30, 0d

    section 4주차
    대본 + 슬라이드                   :        w4a, 2026-12-01, 2026-12-04
    데모 점검 + 리허설                :        w4b, 2026-12-04, 2026-12-07

    section 발표
    발표일                            :crit, milestone, m2, 2026-12-07, 0d
```

| 주차 | 기간 (2026) | 목표 | 완료 기준 |
|---|---|---|---|
| 1 | 11월 11일 ~ 11월 17일 | 환경 설정 + 골격 구성 + 모듈 착수 | 공통 골격이 `main`에 반영되고, 각자의 브랜치에서 모듈 초기 버전이 실행됨 |
| 2 | 11월 18일 ~ 11월 24일 | 모듈 완성 + 병합 | 모든 모듈이 `main`에 병합되고, 배포 직전에 문제가 생기지 않도록 Docker를 미리 구축함 |
| 3 | 11월 25일 ~ 11월 30일 | 통합 + 배포 | 신규 기능 추가 없음. 전체 앱이 처음부터 끝까지 동작하고, 배포와 README 작성이 완료됨 |
| 4 | 12월 1일 ~ 12월 6일 | 발표 준비 | 대본, 슬라이드, 라이브 데모 점검(백업 녹화 포함), 리허설 2회 |
| 🎤 | 12월 7일 | 발표 | |

**기본 원칙:**
- **기본 버전을 먼저, 완성도는 나중에.** 모든 모듈이 처음부터 끝까지 동작한 뒤에 부가 기능을 추가했습니다.
- **주 1회가 아닌 주 2회 진행 상황 공유.** 문제를 조기에 발견하기 위해서입니다.

### Git 워크플로우

먼저 한 명이 **공통 골격**(서로 통신하는 빈 FastAPI 백엔드와 Streamlit 프론트엔드)을 만들어 `main`에 올렸습니다. 이후 각 모듈은 개별 브랜치에서 개발하고, 리뷰를 거친 Pull Request로 병합했습니다.

```mermaid
gitGraph
    commit id: "Shared skeleton"
    branch module-gemini
    checkout module-gemini
    commit id: "Gemini service + router"
    commit id: "RAG + pages"
    checkout main
    branch module-data
    checkout module-data
    commit id: "Movies + Titanic"
    checkout main
    branch module-vision
    checkout module-vision
    commit id: "CNN + YOLO + theme"
    checkout main
    merge module-gemini id: "PR: Gemini + RAG"
    merge module-data id: "PR: Data module"
    merge module-vision id: "PR: Vision modules"
    branch docker-setup
    checkout docker-setup
    commit id: "Dockerfile + start.sh"
    commit id: "Deps + theme fix"
    branch streamlit-deploy
    checkout streamlit-deploy
    commit id: "Cloud launcher" type: HIGHLIGHT
```

<!-- TODO(team): 실제 브랜치명은 module-gemini, docker-setup, streamlit-deploy뿐이므로 module-data / module-vision을 실제 이름으로 수정할 것. -->

모든 작업은 다음과 같은 순서로 진행했습니다.

```bash
git checkout main && git pull           # 1. 최신 main에서 시작
git checkout -b module-xxx              # 2. 개인 브랜치에서 작업 (예: module-gemini)
# 3. 자신이 담당한 라우터, 서비스, 페이지 파일만 수정
git add <files> && git commit -m "short clear message" && git push
# 4. Pull Request 생성 → 팀원 리뷰 → main에 병합
```

`main`에 직접 반영한 변경은 없습니다. Docker 설정처럼 규모가 큰 변경은 먼저 **Draft PR**로 올려, 성급하게 병합하지 않으면서도 다른 팀원이 진행 상황을 확인할 수 있도록 했습니다.

### 병합 충돌 방지

각자 담당 파일이 분리되어 있어 대부분의 작업은 같은 코드를 건드리지 않았습니다. **모든 팀원이 수정하는** 소수의 파일은 미리 파악하고, 이에 대한 규칙을 정했습니다.

```mermaid
flowchart LR
    subgraph OWN["개인 담당 파일: 병렬 작업"]
        direction TB
        O1["backend/routers/<i>module</i>.py"]
        O2["backend/services/<i>module</i>_service.py"]
        O3["frontend/pages/<i>n_Module</i>.py"]
    end

    subgraph SHARED["공유 파일: 합의된 규칙 적용"]
        direction TB
        S1["main.py<br/>라우터당 한 줄"]
        S2["requirements.txt<br/>작은 단위로 커밋"]
        S3["schemas.py<br/>자신의 모델만 추가"]
        S4["style.css / 테마<br/>Ale 담당"]
    end

    OWN -->|"Pull Request + 리뷰"| M[("main")]
    SHARED -->|"작고 독립된 커밋"| M

    classDef own fill:#e9f5db,stroke:#6a994e,color:#1b3a10
    classDef shared fill:#fff3cd,stroke:#d4a017,color:#4a3700
    classDef main fill:#0E3B43,stroke:#0E3B43,color:#ffffff
    class O1,O2,O3 own
    class S1,S2,S3,S4 shared
    class M main
```

| 공유 파일 | 공유되는 이유 | 규칙 |
|---|---|---|
| `backend/main.py` | 모든 모듈의 라우터를 등록함 | 라우터당 한 줄씩, 작고 독립된 커밋으로 반영 |
| `requirements.txt` | 모든 의존성을 관리함 | 패키지는 작은 단위로 커밋하고, Docker 빌드 전 실제 import 기준으로 재정리 |
| `backend/schemas.py` | 공통 요청/응답 모델 | 자신의 모델만 추가하고 다른 사람의 모델은 수정하지 않음 |
| `style.css` / 테마 | 공통 디자인 | 테마를 디자인한 Ale가 담당 |

### 시크릿 관리

API 키는 **한 번도 커밋하지 않았습니다.** 각 개발자는 Git 추적에서 제외된 로컬 `.env`에 키를 보관했고, 저장소에는 플레이스홀더만 담긴 `.env.example`만 포함되어 있습니다. Codespaces와 Streamlit Community Cloud에서는 플랫폼 시크릿으로 키를 주입하며, n8n에서는 내장 자격 증명 저장소(Header Auth 및 Gmail SMTP 자격 증명)에 보관합니다.

---

<a id="roadmap"></a>

## 향후 계획

- [ ] **CI/CD:** PR마다 Docker 이미지를 빌드하고 테스트를 실행하는 GitHub Actions 워크플로우 구축.
- [ ] **자동화 테스트:** Gemini 호출을 모의(mock) 처리하여 API 키 없이도 실행되는, 모든 라우터와 서비스에 대한 pytest 테스트 작성.
- [ ] **RAG 인덱스 영구 저장:** 임베딩을 디스크에 캐시하고 변경된 문서만 다시 임베딩하여, 재시작 속도를 높이고 API 사용량을 줄임.
- [ ] **스트리밍 응답:** Gemini 출력을 토큰 단위로 스트리밍하여 체감 응답 속도 개선.
- [ ] **모델 경량화:** 멀티 스테이지 Docker 빌드와 ONNX 또는 양자화 모델을 적용하여 이미지 용량을 줄이고 CPU 추론 속도 개선.
- [ ] **사용량 보호:** 공개 배포 환경에 요청 횟수 제한과 입력 크기 제한 적용.
- [ ] **컨테이너 호스팅:** 컨테이너 플랫폼에서 Docker 이미지를 실행하여, 개발부터 운영까지 동일한 실행 환경 유지.

---

<a id="license"></a>

## 라이선스

<!-- TODO(team): 팀원 전원과 라이선스를 확정한 뒤 LICENSE 파일을 추가할 것. 포트폴리오 프로젝트에는 MIT가 일반적으로 사용됨. -->
본 프로젝트는 **MIT 라이선스**를 따릅니다. 자세한 내용은 [`LICENSE`](LICENSE)를 참고하시기 바랍니다.

본 프로젝트는 2026년 대학교 기말 텀 프로젝트로 제작되었습니다. 사용한 데이터셋(MovieLens, Titanic)과 사전 학습 모델(ResNet-18, YOLOv8)은 각각의 라이선스 및 이용 약관을 따릅니다.

<div align="center">
<br/>
<sub>Ale, Salsa, Nicole 제작</sub>
</div>
