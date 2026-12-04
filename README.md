<div align="center">

#  분석 노트 · Analysis Notes

### Five AI techniques. One app. One container.

**Generative Q&A · Document-grounded RAG · Image classification · Object detection · Data science & ML**<br/>
served through a FastAPI + Streamlit stack, automated with n8n, packaged with Docker, and deployed on Streamlit Community Cloud.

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

<!-- TODO(Nicole): replace "coming soon" with the real link once the app is live, e.g.
[![Open in Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://YOUR-APP.streamlit.app) -->
** Live demo:** _coming soon on Streamlit Community Cloud_

[Architecture](#architecture) · [Features](#features) · [Getting Started](#getting-started) · [API](#usage) · [Team](#team) · [How We Worked](#how-we-worked)

</div>

---

## At a Glance

|  **5** AI modules |  **2** services |  **2** ways to run |  **3** developers |  **4** weeks |
|:---:|:---:|:---:|:---:|:---:|
| Gemini · Data/ML · CNN · YOLO · RAG | FastAPI backend + Streamlit frontend | Docker container or Streamlit Cloud | One owner per AI domain | Planned, branched, reviewed, shipped |

---

## 📑 Contents

| | |
|---|---|
| [ Overview](#overview) | [ Usage & API Reference](#usage) |
| [ System Architecture](#architecture) | [ Team & Module Ownership](#team) |
| [ Core Features](#features) | [ How We Worked](#how-we-worked) |
| [ Tech Stack](#tech-stack) | [ Roadmap](#roadmap) |
| [ Project Structure](#structure) | [License](#license) |
| [ Getting Started](#getting-started) | |

---

<a id="overview"></a>

##  Overview

Most AI demos show one model in isolation. **분석 노트 (Analysis Notes)** brings **five different AI techniques together in one coherent web app**, and shows how each one is built, served through an API, and presented to users:

| # | Module | Technique | What the user does |
|:---:|---|---|---|
| 1 |  **Gemini** | Generative AI | Asks any question and gets an answer from Google Gemini |
| 2 |  **Data / ML** | Data analysis & machine learning | Explores the MovieLens and Titanic datasets and their ML results |
| 3 |  **CNN** | Image classification | Uploads a photo and sees whether it's a dog or a cat, with confidence scores and an attention map |
| 4 |  **YOLO** | Object detection | Uploads an image and sees detected objects with bounding boxes |
| 5 |  **RAG** | Retrieval-Augmented Generation | Asks about the app itself and gets answers grounded in its own docs, with citations |

<!--
  TODO(Salsa): check the Module 2 row and describe exactly what the Data page shows (charts, model, metrics).
  TODO(Ale): check the Module 3 and 4 rows (classes, YOLO details).
-->

**Why it stands out**

- ** One product, not five demos.** A shared design system, home page, language switcher, and day/night mode make five techniques feel like one app.
- ** Clean separation of concerns.** All model logic lives behind a FastAPI backend, and the frontend only talks HTTP, following an MVC-style flow: Streamlit (View) → FastAPI (Controller) → Services (Model).
- ** Trustworthy AI.** The RAG module answers only from retrieved sources, cites them, and says so explicitly when the docs don't contain the answer.
- ** Questions get answered automatically.** Visitor questions from the FAQ form flow into an n8n workflow that drafts a Gemini-powered reply and emails it, with a fallback to the team when the AI can't answer.
- ** Runs anywhere.** The whole stack builds into one Docker image, and the same code deploys to Streamlit Community Cloud without changing any module.

---

<a id="architecture"></a>

##  System Architecture

The app is split into a **Streamlit frontend** (what users see) and a **FastAPI backend** (where all model logic runs). The frontend never imports model code. Each page sends HTTP requests to the backend, and the backend routes them to the matching service.

```mermaid
flowchart LR
    U[" User (browser)"] -->|"HTTPS"| FE

    subgraph APP["Analysis Notes runtime"]
        direction LR
        subgraph FE["Streamlit frontend (View)"]
            HOME["Home<br/>module cards · theme<br/>language · day/night · FAQ"]
            P1["1 · Gemini"]
            P2["2 · Data / ML"]
            P3["3 · CNN"]
            P4["4 · YOLO"]
            P5["5 · RAG"]
        end

        subgraph BE["FastAPI backend (Controller), 127.0.0.1:8000, internal only"]
            R1["/gemini"]
            R2["Data / ML routes"]
            R3["/cnn/predict"]
            R4["YOLO routes"]
            RF["/faq/question"]
            GS["gemini_service<br/>lazy client"]
            RS["rag_service<br/>chunk · embed · cosine top-3"]
            DS["Data / ML service<br/>pandas · scikit-learn"]
            CS["CNN service<br/>ResNet-18"]
            YS["YOLO service<br/>YOLOv8n"]
        end

        DOCS[("data/rag_docs/*.md")]
        DATA[("MovieLens .dat<br/>Titanic .csv")]
    end

    GEM[" Google Gemini API<br/>generation + embeddings"]
    N8N[" n8n workflow<br/>FAQ auto-reply"]
    MAIL[" Gmail SMTP<br/>visitor + team"]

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
    RF -->|"webhook"| N8N
    N8N -->|"draft answer"| GEM
    N8N --> MAIL
```

### How a request flows end-to-end

1. **The user interacts with a page.** For example, they ask the RAG page a question or upload a photo on the CNN page.
2. **The page calls the backend** at `BACKEND_URL`, with a timeout and clear Korean error messages for connection problems.
3. **A FastAPI router validates the input** and passes it to its service. Services keep loaded models and embeddings in module-level state, so heavy work happens once and is reused.
4. **The service runs the model:** a Gemini call, an embedding search, a CNN forward pass, a YOLO inference, or a pandas/scikit-learn computation.
5. **The backend returns a plain JSON dict** on success, or an `HTTPException` with a Korean message.
6. **The page renders the result** as answers, charts, progress bars, bounding boxes, or a 3D attention map.

### Two ways to run, one codebase

The FastAPI backend is never exposed publicly. It always runs on `127.0.0.1:8000` next to the frontend. What differs between the two runtimes is **who starts it**:

```mermaid
flowchart TB
    CODE[" Same repository<br/>backend/ · frontend/ · data/"]

    CODE --> DOCKER
    CODE --> CLOUD

    subgraph DOCKER[" Docker (local, Codespaces, any server)"]
        direction TB
        D1["start.sh"] --> D2["uvicorn backend.main:app<br/>127.0.0.1:8000 (background)"]
        D1 --> D3["streamlit run app.py<br/>0.0.0.0:7860"]
    end

    subgraph CLOUD["☁️ Streamlit Community Cloud (live demo)"]
        direction TB
        C1["frontend/streamlit_app.py<br/>(launcher)"] --> C2["starts uvicorn once<br/>as a subprocess, waits until ready"]
        C1 --> C3["runs app.py unchanged"]
    end

    classDef code fill:#0E3B43,stroke:#0E3B43,color:#ffffff
    class CODE code
```

- **Docker:** `start.sh` starts Uvicorn in the background, then launches Streamlit from `frontend/` so the team theme loads.
- **Streamlit Community Cloud:** the platform only runs Streamlit, so a small launcher (`frontend/streamlit_app.py`) starts the backend once per server process, waits until its port answers, and then runs the regular home page. **No module code was changed to deploy.**

---

<a id="features"></a>

##  Core Features

###  Conversational AI
- **Free-form Q&A with Google Gemini**, with example questions to get started.
- **A fault-isolated AI layer.** The Gemini client is created lazily on the first request, so a missing or invalid API key only affects the Gemini and RAG pages. The vision and data modules keep working.
- **A clear error contract:** `400` for an empty question, `429` for a rate limit, `500` for a missing key, and `502` for an upstream Gemini failure, each with a Korean message.

###  Document-Grounded Answers (RAG)
- **Heading-aware chunking.** Each help document in `data/rag_docs/` is split on `##` headings, so each chunk covers one topic.
- **Asymmetric retrieval embeddings** with `gemini-embedding-001`: chunks use `RETRIEVAL_DOCUMENT` and queries use `RETRIEVAL_QUERY`.
- **Dependency-light vector search.** NumPy cosine similarity returns the top 3 chunks, with no vector database needed.
- **Hallucination guardrails.** The model must answer only from the sources, in Korean, citing them as `[n]`. When the sources don't cover the question, it replies with exactly "문서에서 해당 정보를 찾을 수 없습니다."
- **Transparent evidence.** Sources are shown with similarity bars, and a "근거만 검색" (evidence only) mode returns just the retrieval results.

```mermaid
sequenceDiagram
    autonumber
    actor U as User
    participant P as Streamlit RAG page
    participant API as FastAPI /gemini/rag
    participant R as rag_service
    participant G as Gemini API

    Note over R: Help docs are already split by heading<br/>and embedded (RETRIEVAL_DOCUMENT)
    U->>P: Types a question, clicks 답변 받기
    P->>API: POST /gemini/rag
    API->>R: Question
    R->>G: Embed the question (RETRIEVAL_QUERY)
    G-->>R: Question vector
    R->>R: Cosine similarity vs. every chunk, keep top 3
    R->>G: Question + 3 numbered sources + "answer only from these"
    G-->>R: Korean answer with [1] [2] [3] citations
    R-->>API: Answer + sources + similarity scores
    API-->>P: JSON response
    P-->>U: Answer, cited sources, similarity bars
```

###  Computer Vision
<!-- TODO(Ale): expand with your exact features (YOLO classes, thresholds, visualization details). -->
- **Dog vs. cat classification** with a pretrained **ResNet-18**. When the model can't decide confidently, it returns **"불확실" (uncertain)** instead of guessing.
- **Explainable results** in a result dialog with three tabs:
  - per-group scores
  - ImageNet top-5 predictions
  - a **3D attention map** (Plotly surface) showing which parts of the photo the model relied on
- **Object detection** with **Ultralytics YOLOv8n**, which draws bounding boxes and labels on uploaded images.
- **Sample images** in `data/sample_images/`, so anyone can try the models without their own files.

###  Data Analysis & Machine Learning
<!-- TODO(Salsa): expand with your exact features (analyses, model(s), metrics, charts). -->
- **MovieLens analysis** based on `movies.dat`, `ratings.dat`, and `users.dat`.
- **Titanic survival modeling** on `titanic.csv` / `test.csv` with pandas and scikit-learn.

###  Automated FAQ Replies (n8n)

When a visitor submits the FAQ form on the home page, the question doesn't just sit in a database. An **n8n workflow** ("분석 노트 · FAQ 자동 답변") answers it by email within moments:

```mermaid
flowchart LR
    F[" Home page<br/>FAQ form"] -->|"POST /faq/question"| API[" FastAPI"]
    API -->|"forwards the question"| W

    subgraph N8N["⚙️ n8n · 분석 노트 FAQ 자동 답변"]
        direction LR
        W[" FAQ Question<br/>Webhook (POST)"] --> BP[" Build Prompt"]
        BP --> AG[" Ask Gemini<br/>HTTP + Header Auth"]
        AG --> FE[" Format Email"]
        FE --> OK{"Answer OK?"}
    end

    OK -->|"true"| EV[" Email Visitor<br/>BCC → COPY_TO"]
    OK -->|"false"| ET[" Email Team<br/>'직접 답변 필요'"]

    classDef ok fill:#e9f5db,stroke:#6a994e,color:#1b3a10
    classDef fail fill:#fde2e4,stroke:#d6687a,color:#3a0d12
    class EV ok
    class ET fail
```

| Node | What it does |
|---|---|
| **FAQ Question** (Webhook) | Receives the visitor's name, email, question, and language from FastAPI |
| **Build Prompt** (Code) | Builds the Gemini prompt from a project summary, the question, and the visitor's language; holds the `TEAM_EMAIL` and `COPY_TO` settings |
| **Ask Gemini** (HTTP Request) | Calls the Gemini API, authenticated with an n8n **Header Auth** credential, so the key never appears in the workflow |
| **Format Email** (Code) | Turns Gemini's answer into a clean email body |
| **Answer OK?** (IF) | Checks that Gemini returned a usable answer |
| **Email Visitor** (Send Email) | Sends the answer to the visitor, with the team in **BCC** (`COPY_TO`) so everyone sees what went out |
| **Email Team (fallback)** (Send Email) | If Gemini fails, emails the whole team that the question needs a **direct, human answer**, so no question is ever silently dropped |

Both email nodes send through **Gmail SMTP**. The AI's answers stay grounded: the prompt tells Gemini to use only the project summary, reply in the visitor's language, and hand the question to the team instead of inventing details.

<!-- TODO(Nicole): export the workflow (n8n → ⋯ → Download) and commit it, e.g. as n8n/faq_auto_reply.json, then link it here. -->

###  Unified Experience
- **A home page with module cards** linking to all five modules, plus an MVC flow diagram of how the app works.
- **A multilingual interface** with a language switcher, and a **day/night mode** with hand-tuned color palettes.
- **An FAQ dialog with a question form** that sends visitor questions to the backend.
- **Korean-friendly rendering.** Markdown bold breaks when a Korean particle follows `**text**` directly (e.g. `**FastAPI**는`), so AI answers are converted to HTML bold.

---

<a id="tech-stack"></a>

##  Tech Stack

| Layer | Technology | Why we chose it |
|---|---|---|
| **Language** | Python 3.11 | One language across ML, backend, and frontend. 3.11 is the team standard for PyTorch and Ultralytics compatibility. |
| **Backend** | FastAPI · Uvicorn · Pydantic | Fast, typed request validation and automatic OpenAPI docs. Creates a clean boundary between UI and models. |
| **Frontend** | Streamlit (multipage) · Plotly | Interactive ML pages built quickly in pure Python, one page per module. |
| **Generative AI** | Google Gemini via `google-genai` | Strong Korean output, fast responses, and a free tier suited to a student project. |
| **Embeddings** | `gemini-embedding-001` | Task-specific embeddings (`RETRIEVAL_DOCUMENT` / `RETRIEVAL_QUERY`) improve retrieval quality. |
| **Vector search** | NumPy | The document set is small, so in-memory cosine search is simpler and faster than running a vector DB. |
| **Deep learning** | PyTorch · torchvision (ResNet-18) | Mature pretrained models. CPU-only wheels keep deployments small. |
| **Object detection** | Ultralytics YOLOv8 | A strong pretrained detector with a simple Python API. |
| **Data / ML** | pandas · scikit-learn | The standard tools for tabular analysis and classic ML. |
| **Workflow automation** | n8n · Gmail SMTP | A visual, low-code workflow for the FAQ email pipeline: easy to inspect, change, and extend without touching the app code. |
| **Containerization** | Docker (`python:3.11-slim-bookworm`) | One reproducible image for the whole stack. |
| **Hosting** | Streamlit Community Cloud | Free hosting built for Streamlit apps, deployed straight from GitHub with built-in secret management. |
| **Dev environment** | GitHub Codespaces | A cloud Linux environment with Docker, usable from locked-down university lab PCs. |

<!-- TODO(Ale/Salsa): add any library your module uses that's missing above. -->

---

<a id="structure"></a>

##  Project Structure

```text
FINAL_PROJECT/
├── backend/                  # FastAPI app (Controller + Services)
│   ├── main.py               # creates the app and registers every module's router
│   ├── schemas.py            # shared request/response models
│   ├── storage.py
│   ├── routers/              # one router per module (e.g. gemini.py)
│   └── services/             # model logic (e.g. gemini_service.py, rag_service.py)
├── frontend/                 # Streamlit app (View)
│   ├── app.py                # home page: module cards, MVC flow, FAQ, team footer
│   ├── streamlit_app.py      # Streamlit Cloud launcher (starts the backend, then runs app.py)
│   ├── common.py             # shared theme, language switcher, day/night mode
│   ├── pages/                # 1_Gemini · 2_Data_ML · 3_CNN · 4_YOLO · 5_RAG
│   ├── assets/               # style.css, theme.css, logo
│   └── .streamlit/config.toml
├── data/
│   ├── rag_docs/             # Korean help docs used by the RAG module
│   ├── sample_images/        # images to try the vision modules
│   ├── movies.dat · ratings.dat · users.dat   # MovieLens
│   └── titanic.csv · test.csv                 # Titanic
├── Dockerfile                # single-container build (backend + frontend)
├── start.sh                  # container entrypoint
├── requirements.txt          # Python dependencies (CPU-only PyTorch)
├── packages.txt              # system libraries for Streamlit Cloud (OpenCV/YOLO)
├── .streamlit/config.toml    # theme copy for Streamlit Cloud
├── yolov8n.pt                # YOLO model weights
└── .env.example              # environment variable template (no real keys)
```

---

<a id="getting-started"></a>

##  Getting Started

### Prerequisites

- **Python 3.11**
- **Git**
- **Docker** (optional, only for the container run)
- **A Google Gemini API key** from [Google AI Studio](https://aistudio.google.com/), needed only for the Gemini and RAG pages

### Option A: Run locally

**1. Clone the repository**

```bash
git clone https://github.com/alesct/FINAL_PROJECT.git
cd FINAL_PROJECT
```

**2. Create and activate a virtual environment**

<table>
<tr><th>macOS / Linux</th><th>Windows (Command Prompt)</th></tr>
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

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Set up environment variables**

Copy `.env.example` to `.env` (`cp` on macOS/Linux, `copy` on Windows), then replace `your-gemini-api-key-here` with your real key. `.env` is git-ignored, so it's never committed.

**5. Start the backend (terminal 1, from the repo root)**

```bash
uvicorn backend.main:app --reload --port 8000
```

Interactive API docs: http://localhost:8000/docs

**6. Start the frontend (terminal 2)**

```bash
cd frontend
streamlit run app.py
```

Open http://localhost:8501.

### Option B: Run with Docker

```bash
docker build -t final-project .
docker run --rm -p 7860:7860 -e GEMINI_API_KEY final-project
```

Open http://localhost:7860 once the logs show both `Application startup complete.` and `You can now view your Streamlit app`.

`-e GEMINI_API_KEY` (with no value) passes the key from your shell environment into the container, so it's never written to a file or baked into the image. In GitHub Codespaces, store it as a Codespaces secret.

### Option C: Deploy to Streamlit Community Cloud

1. On [share.streamlit.io](https://share.streamlit.io), choose **Create app** and point it to `frontend/streamlit_app.py` (the launcher, not `app.py`).
2. Under **Advanced settings**, select **Python 3.11** and add these secrets:
   ```toml
   GEMINI_API_KEY = "your-gemini-api-key"
   BACKEND_URL = "http://127.0.0.1:8000"
   ```
3. Click **Deploy**. Streamlit Cloud installs `requirements.txt` (CPU-only PyTorch) and `packages.txt` (system libraries), and the launcher starts the backend automatically.

### Environment variables

| Variable | Description | Required | Example value |
|---|---|---|---|
| `GEMINI_API_KEY` | Google AI Studio API key for the Gemini and RAG modules | Yes, for Modules 1 & 5 | `your-gemini-api-key-here` |
| `GEMINI_MODEL` | Gemini model used for text generation | No | `gemini-3.6-flash` |
| `GEMINI_EMBED_MODEL` | Model used to embed RAG chunks and queries | No | `gemini-embedding-001` |
| `BACKEND_URL` | Where the frontend reaches the API | No | `http://localhost:8000` (local), `http://127.0.0.1:8000` (Docker, Cloud) |
| `PORT` | Port Streamlit listens on inside the container | No | `7860` |
| `N8N_WEBHOOK_URL` | Production URL of the n8n "FAQ Question" webhook; FAQ questions are forwarded here | No (FAQ emails are off without it) | `https://your-n8n-host/webhook/...` |

<!-- TODO(Ale/Salsa): add any environment variables your modules read.
     TODO(Nicole): confirm the real variable name the backend uses for the n8n webhook URL. -->

**n8n settings** (configured inside n8n, not in this repo): `TEAM_EMAIL` and `COPY_TO` in the **Build Prompt** node, a **Header Auth** credential holding the Gemini key for **Ask Gemini**, and a **Gmail SMTP** credential on both email nodes.

---

<a id="usage"></a>

## 🔌 Usage & API Reference

With the backend running, the full interactive reference is at **`/docs`** (Swagger UI) and **`/redoc`**.

### Gemini & RAG

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/gemini/ask` | Ask Gemini a free-form question |
| `POST` | `/gemini/rag/search` | Return the top 3 matching document chunks with similarity scores (no generation) |
| `POST` | `/gemini/rag` | Answer from the retrieved chunks with `[n]` citations, plus the sources used |

<!-- TODO(Nicole): confirm the request field name in 질문_요청 (backend/schemas.py) and update the examples below. -->

```bash
# Ask Gemini
curl -X POST http://localhost:8000/gemini/ask \
  -H "Content-Type: application/json" \
  -d '{"질문": "FastAPI와 Streamlit의 차이를 한 문단으로 설명해 줘."}'

# Grounded answer (RAG)
curl -X POST http://localhost:8000/gemini/rag \
  -H "Content-Type: application/json" \
  -d '{"질문": "CNN이 불확실이라고 나오는 건 언제야?"}'
```

| Status | Meaning |
|---|---|
| `400` | The question is empty |
| `429` | Gemini rate limit reached; try again shortly |
| `500` | `GEMINI_API_KEY` isn't set on the server |
| `502` | Gemini returned an error |

### Vision

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/cnn/predict` | Upload an image (`multipart/form-data`, field `file`); returns the label, confidence, group scores, top-5, and attention map |

```bash
curl -X POST http://localhost:8000/cnn/predict -F "file=@data/sample_images/your-image.jpg"
```

<!--
  TODO(Ale): add the YOLO endpoint(s) to the Vision table.
  TODO(Salsa): add a "Data / ML" table with your endpoints.
-->

### Adding knowledge to the RAG module

1. Add or edit a Markdown file in `data/rag_docs/`.
2. Put each topic under its own `## ` heading, since each heading becomes one searchable chunk.
3. Restart the backend so the documents are re-embedded.

---

<a id="team"></a>

##  Team & Module Ownership

<table>
<tr>
<td align="center" width="33%">
<a href="https://github.com/alesct"><img src="https://github.com/alesct.png?size=120" width="90" alt="Ale"/><br/><b>Ale</b></a><br/>
<sub>🅱 Vision & Product Design</sub><br/>
<sub>CNN · YOLO · Theme · Home page</sub>
</td>
<td align="center" width="33%">
<a href="https://github.com/salsabilaslh"><img src="https://github.com/salsabilaslh.png?size=120" width="90" alt="Salsa"/><br/><b>Salsa</b></a><br/>
<sub>🅰 Data Science & ML</sub><br/>
<sub>MovieLens · Titanic</sub>
</td>
<td align="center" width="33%">
<a href="https://github.com/canlasnicole"><img src="https://github.com/canlasnicole.png?size=120" width="90" alt="Nicole"/><br/><b>Nicole</b></a><br/>
<sub>© Language AI & Infrastructure</sub><br/>
<sub>Gemini · RAG · n8n · Docker · Deployment · README</sub>
</td>
</tr>
</table>

### Nicole: Language AI & Infrastructure

- **Built a grounded RAG system without frameworks.** No LangChain and no vector DB: heading-aware chunking, asymmetric retrieval embeddings, NumPy cosine search, and a citation-enforcing prompt with an explicit "not found" fallback that suppresses hallucinations.
- **Designed fault isolation into the AI layer.** Lazy client initialization means a missing key never takes down the vision or data modules, and upstream failures map to a clear `400/429/500/502` contract.
- **Fixed a Korean-specific rendering bug.** Markdown's bold rule fails when Korean particles follow `**text**`, so AI answers are converted to HTML bold before rendering.
- **Containerized a two-process, multi-model app into one image.**
  - CPU-only PyTorch for a smaller image
  - ResNet-18 weights baked in at build time, so there's no cold-start download
  - non-root runtime with writable cache paths
  - proxy-friendly Streamlit settings
- **Deployed without touching any module code.** Wrote a Streamlit Cloud launcher that starts FastAPI as a subprocess exactly once per server, waits for readiness by probing the port, and then runs the unchanged home page. Added `packages.txt` and a root theme config for parity with Docker.
- **Automated the FAQ inbox with n8n.** Built a webhook → Gemini → email workflow that answers visitor questions in their own language, BCCs the team on every reply, and falls back to a "needs a direct answer" alert when the AI fails. Credentials live in n8n's credential store, never in the workflow.
- **Set up repo hygiene and secrets handling:**
  - the repo's first `.gitignore`
  - dependencies rebuilt from actual imports
  - a placeholder-only `.env.example`
  - LF enforcement for shell scripts
  - keys injected only through platform secrets

### Ale: Computer Vision & Product Design

<!-- TODO(Ale): replace or extend with 3–5 bullets on your technical challenges and decisions. -->
- **Built the CNN classifier** on a pretrained ResNet-18, with an **uncertainty result** for low-confidence photos and **explainable output**: group scores, ImageNet top-5, and a 3D attention map.
- **Built YOLOv8 object detection** with Ultralytics.
- **Designed the product experience:**
  - the shared theme
  - the home page with module cards and an MVC flow diagram
  - a multilingual interface with day/night palettes
  - the FAQ dialog with a backend-connected question form

### Salsa: Data Science & Machine Learning

<!-- TODO(Salsa): replace or extend with 3–5 bullets on your technical challenges and decisions. -->
- **Built the data analysis and ML module** on the MovieLens and Titanic datasets with pandas and scikit-learn.

---

<a id="how-we-worked"></a>

##  How We Worked

We ran the project like a small engineering team. We set clear ownership, a fixed timeline, a shared Git workflow, and kept one source of truth for progress: a shared Notion page with a checklist and a task board.

### Delegating the work

We split the work by **AI domain** rather than by layer (frontend vs. backend). That way, each person owns their modules **end-to-end** (service, API route, and Streamlit page) and can build, test, and demo them independently.

```mermaid
flowchart TB
    T[" Term project<br/>5 AI modules · 1 app"]

    T --> A["🅰 Data<br/><b>Salsa</b>"]
    T --> B["🅱 Vision<br/><b>Ale</b>"]
    T --> C["© Language<br/><b>Nicole</b>"]

    A --> A1[" Module 2<br/>MovieLens + Titanic<br/>EDA & ML"]

    B --> B1[" Module 3<br/>CNN"]
    B --> B2[" Module 4<br/>YOLO"]
    B --> B3[" Theme +<br/>home page"]

    C --> C1[" Module 1<br/>Gemini"]
    C --> C2[" Module 5<br/>RAG"]
    C --> C3[" Docker · Deploy<br/>· n8n · README"]

    classDef root fill:#0E3B43,stroke:#0E3B43,color:#ffffff
    classDef salsa fill:#fde2e4,stroke:#d6687a,color:#3a0d12
    classDef ale fill:#dbeafe,stroke:#3b82f6,color:#0b2545
    classDef nicole fill:#e9f5db,stroke:#6a994e,color:#1b3a10
    class T root
    class A,A1 salsa
    class B,B1,B2,B3 ale
    class C,C1,C2,C3 nicole
```

| Role | Owner | Owns | Why this split |
|---|---|---|---|
| **A · Data** | Salsa | Module 2: MovieLens + Titanic EDA and ML | The heaviest module (notebooks, pandas, modeling), so it got a dedicated owner |
| **B · Vision** | Ale | Modules 3 & 4: CNN + YOLO, plus the theme and home page | CNN and YOLO share the same upload → inference → visualize pattern, which frees time for product design |
| **C · Language** | Nicole | Modules 1 & 5: Gemini + RAG, plus Docker, deployment, and README | Both modules use the Gemini API, and their lighter scope leaves room for infrastructure and documentation |

### Timeline

We worked backwards from the presentation date, so integration and deployment got their own week instead of being squeezed in at the end.

```mermaid
gantt
    title Project timeline (2026)
    dateFormat YYYY-MM-DD
    axisFormat %b %d

    section Week 1
    Setup + shared skeleton           :done,   w1a, 2026-11-11, 2026-11-14
    Rough version of each module      :done,   w1b, 2026-11-13, 2026-11-18

    section Week 2
    Finish modules + merge into main  :active, w2a, 2026-11-18, 2026-11-25
    Docker working early              :active, w2b, 2026-11-19, 2026-11-25

    section Week 3
    Integrate + test end to end       :        w3a, 2026-11-25, 2026-11-29
    Deploy + README                   :        w3b, 2026-11-26, 2026-11-30
    App fully assembled               :crit, milestone, m1, 2026-11-30, 0d

    section Week 4
    Script + slides                   :        w4a, 2026-12-01, 2026-12-04
    Demo test + rehearsals            :        w4b, 2026-12-04, 2026-12-07

    section Presentation
    Presentation day                  :crit, milestone, m2, 2026-12-07, 0d
```

| Week | Dates (2026) | Goal | Definition of done |
|---|---|---|---|
| 1 | Nov 11 – Nov 17 | Setup + skeleton + start modules | Shared skeleton in `main`; everyone has a rough version of their module running on their own branch |
| 2 | Nov 18 – Nov 24 | Finish modules + merge | All modules merged into `main`; Docker working early so deployment isn't a last-minute surprise |
| 3 | Nov 25 – Nov 30 | Integrate + deploy | No new features. The full app runs end-to-end, is deployed, and the README is done |
| 4 | Dec 1 – Dec 6 | Presentation prep | Script, slides, live demo tested (with a backup recording), two rehearsals |
| 🎤 | Dec 7 | Presentation | |

**Ground rules:**
- **Basic version first, polish later.** Every module had to work end-to-end before anyone added extras.
- **Check in twice a week**, not once, so blockers surface early.

### Git workflow

One person first built a **shared skeleton** (an empty FastAPI backend and Streamlit frontend already talking to each other) and pushed it to `main`. From there, each module grew on its own branch and came back through a reviewed Pull Request:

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

<!-- TODO(team): only module-gemini, docker-setup and streamlit-deploy are real branch names; update module-data / module-vision to the real ones. -->

Every work session followed the same loop:

```bash
git checkout main && git pull           # 1. start from the latest main
git checkout -b module-xxx              # 2. work on your own branch (e.g. module-gemini)
# 3. edit only your own router, service, and page files
git add <files> && git commit -m "short clear message" && git push
# 4. open a Pull Request → a teammate reviews → merge into main
```

Nothing went directly into `main`. Larger changes, like the Docker setup, were first opened as **draft PRs**, so others could follow the work without merging it too early.

### Avoiding merge conflicts

Because each person owns separate files, most work never touches the same lines. We identified the few files **everyone** edits and agreed on rules for them up front:

```mermaid
flowchart LR
    subgraph OWN[" Own files: everyone works in parallel"]
        direction TB
        O1["backend/routers/<i>module</i>.py"]
        O2["backend/services/<i>module</i>_service.py"]
        O3["frontend/pages/<i>n_Module</i>.py"]
    end

    subgraph SHARED[" Shared files: agreed rules"]
        direction TB
        S1["main.py<br/>one line per router"]
        S2["requirements.txt<br/>small commits"]
        S3["schemas.py<br/>add only your own models"]
        S4["style.css / theme<br/>owned by Ale"]
    end

    OWN -->|"Pull Request + review"| M[("main")]
    SHARED -->|"small, separate commits"| M

    classDef own fill:#e9f5db,stroke:#6a994e,color:#1b3a10
    classDef shared fill:#fff3cd,stroke:#d4a017,color:#4a3700
    classDef main fill:#0E3B43,stroke:#0E3B43,color:#ffffff
    class O1,O2,O3 own
    class S1,S2,S3,S4 shared
    class M main
```

| Shared file | Why it's shared | Our rule |
|---|---|---|
| `backend/main.py` | Registers every module's router | One line per router, in small, separate commits |
| `requirements.txt` | Lists every dependency | Add packages in small commits; rebuilt from the code's actual imports before Docker |
| `backend/schemas.py` | Shared request/response models | Add your own models only; don't edit other people's |
| `style.css` / theme | Shared look and feel | Owned by Ale, who designed the theme |

### Keeping secrets safe

API keys were **never committed**. Each developer kept their key in a local, git-ignored `.env`, and the repo only contains a placeholder `.env.example`. In Codespaces and on Streamlit Community Cloud, the key is injected as a platform secret, and in n8n it lives in the built-in credential store (Header Auth and Gmail SMTP credentials).

---

<a id="roadmap"></a>

##  Roadmap

- [ ] **CI/CD:** a GitHub Actions workflow that builds the Docker image and runs tests on every PR.
- [ ] **Automated tests:** pytest coverage for every router and service, with mocked Gemini calls so tests run without an API key.
- [ ] **Persistent RAG index:** cache embeddings to disk and only re-embed changed documents, for faster restarts and less API usage.
- [ ] **Streaming responses:** stream Gemini output token by token for faster perceived response time.
- [ ] **Lighter models:** a multi-stage Docker build plus ONNX or quantized models for smaller images and faster CPU inference.
- [ ] **Usage protection:** rate limiting and input size limits on the public deployment.
- [ ] **Container hosting:** run the Docker image on a container platform to keep one identical runtime from development to production.

---

<a id="license"></a>

##  License

<!-- TODO(team): confirm the license with everyone, then add a LICENSE file. MIT is a common choice for portfolio projects. -->
This project is licensed under the **MIT License**. See [`LICENSE`](LICENSE) for details.

Built as a university final term project in 2026. The datasets (MovieLens, Titanic) and pretrained models (ResNet-18, YOLOv8) remain subject to their own licenses and terms of use.

<div align="center">
<br/>
<sub>Made with by Ale, Salsa & Nicole</sub>
</div>
